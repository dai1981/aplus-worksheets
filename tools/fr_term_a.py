# -*- coding: utf-8 -*-
"""
France Maths Terminale (spécialité) : unités d’analyse 1–7
récurrence, limites de suites, limites de fonctions, continuité, dérivation et convexité, logarithme, fonctions trigonométriques.
Chaque unité : fonction u_xxx(R) → dict(slug, dom, std, title, short, meta, kb, ks, body, faq, sets=[(titre, [(maker, n)])]).
"""
import math
from fractions import Fraction as Fr
from fr_ly1 import *  # noqa: F401,F403
from fr_ly1 import d, fq, E, nz, M, L, U, FR, MINUS, dk, P2, sq, pif, trig_val, vtab


def S(t):
    return "<sup>%s</sup>" % t


def ssub(n):
    return str(n).replace("-", MINUS)


def ex_(t):
    return "e" + S(t)


def pw(b, n):
    """b^n en texte (b texte)"""
    return b if n == 1 else "%s%s" % (b, S(n))


def mono(a, n, v="x"):
    return E((a, pw(v, n) if n else ""))


def cq(a, base):
    """a × base (base comme 3ⁿ ou (1/2)ⁿ) : 4 × 3ⁿ, −3ⁿ, 2(1/2)ⁿ"""
    a = Fr(a)
    if a == 1:
        return base
    if a == -1:
        return MINUS + base
    return "%s × %s" % (fq(a), base) if base[0].isdigit() else fq(a) + base


def cqe(a, base, b):
    """a × base + b"""
    t = cq(a, base)
    b = Fr(b)
    return t if b == 0 else "%s %s %s" % (t, "+" if b > 0 else MINUS, fq(abs(b)))


def poly(cs, v="x"):
    """cs : {exposant: coefficient}"""
    return E(*[(cs[k], pw(v, k) if k else "") for k in sorted(cs, reverse=True)])


# ============================================================ 1. récurrence
def u_recurrence(R):
    def s1():
        a, b, c, k = R.choice([2, 3, -1, Fr(1, 2), -2]), nz(R, -5, 5), R.randint(-4, 6), R.randint(2, 4)
        u = [Fr(c)]
        for _ in range(k):
            u.append(a * u[-1] + b)
        return M("(%s) est définie par %s = %s et %s = %s. Calcule %s." % (U("n"), U(0), d(c), U("n+1"), E((a, U("n")), (b, "")), U(k)),
                 fq(u[k]), [fq(u[k - 1]), fq(u[k] + b), fq(a * u[k] + b), fq(u[k - 1] + b)],
                 "On calcule de proche en proche : %s. Donc <b>%s = %s</b>." % (", ".join("%s = %s" % (U(i), fq(u[i])) for i in range(1, k + 1)), U(k), fq(u[k])))

    SUMS = [("1 + 3 + 5 + … + (2n − 1) = n²", lambda m: m * m, lambda m: "1 + 3 + … + %d" % (2 * m - 1), "n²"),
            ("1 + 2 + … + n = n(n + 1) ÷ 2", lambda m: m * (m + 1) // 2, lambda m: "1 + 2 + … + %d" % m, "n(n + 1) ÷ 2"),
            ("1² + 2² + … + n² = n(n + 1)(2n + 1) ÷ 6", lambda m: m * (m + 1) * (2 * m + 1) // 6, lambda m: "1² + 2² + … + %d²" % m, "n(n + 1)(2n + 1) ÷ 6"),
            ("1 + 2 + 2² + … + 2ⁿ = 2ⁿ⁺¹ − 1", lambda m: 2 ** (m + 1) - 1, lambda m: "1 + 2 + 2² + … + 2" + S(m), "2ⁿ⁺¹ − 1"),
            ("1³ + 2³ + … + n³ = (n(n + 1) ÷ 2)²", lambda m: (m * (m + 1) // 2) ** 2, lambda m: "1³ + 2³ + … + %d³" % m, "(n(n + 1) ÷ 2)²")]

    def s2():
        t, f, w, form = R.choice(SUMS)
        m = R.randint(6, 30)
        if f(m) > 10 ** 6:
            return None
        return M("On a démontré par récurrence que %s. Calcule %s." % (t, w(m)), d(f(m)), [d(f(m - 1)), d(f(m + 1)), d(f(m) + m)],
                 "On remplace n par %d dans %s : <b>%s</b>." % (m, form, d(f(m))))

    def s3():
        q, L_ = R.choice([2, 3, Fr(1, 2), -2, Fr(1, 3)]), R.randint(-6, 6)
        b = L_ * (1 - q)
        c = nz(R, -5, 5)
        if b.denominator != 1:
            return None
        qs = "(%s)" % fq(q) if q < 0 or q.denominator != 1 else fq(q)
        form = lambda k, cc, LL: cqe(cc, qs + S(k), LL)
        return M("(%s) vérifie %s = %s. On veut montrer par récurrence que %s = %s. Hérédité : on suppose %s = %s. Que vaut alors %s ?"
                 % (U("n"), U("n+1"), E((q, U("n")), (b, "")), U("n"), form("n", c, L_), U("n"), form("n", c, L_), U("n+1")),
                 form("n+1", c, L_), [form("n", c, L_), form("n+1", c, q * L_ + b + 1), form("n+1", c + 1 if c != -1 else c - 1, L_), form("n+1", c * q, L_)],
                 "%s = %s(%s) %s = %s : c’est <b>P(n + 1)</b>." % (U("n+1"), fq(q), form("n", c, L_), ("+ " + d(b)) if b >= 0 else ("− " + d(-b)), form("n+1", c, L_)))

    def s4():
        k = R.choice(["diff", "diff2", "geo"])
        if k == "diff":
            a, b = R.randint(1, 5), R.randint(-9, 9)
            sgn = R.choice([1, -1])
            dd = E((sgn * a, "n²"), (sgn * abs(b) if b else 0, "")) if True else ""
            ans = "croissante" if sgn > 0 else "décroissante"
            return M("Pour tout n, %s − %s = %s. Quel est le sens de variation de (%s) ?" % (U("n+1"), U("n"), E((sgn, "n²"), (sgn * a, "")), U("n")),
                     ans, ["décroissante" if sgn > 0 else "croissante", "constante", "on ne peut pas savoir"],
                     "La différence est %s pour tout n : la suite est <b>%s</b>." % ("strictement positive" if sgn > 0 else "strictement négative", ans))
        if k == "diff2":
            a = R.randint(2, 9)
            ans = "décroissante"
            return M("Pour tout n ⩾ 1, %s ÷ %s = %s et les termes sont strictement positifs. Quel est le sens de variation de (%s) ?" % (U("n+1"), U("n"), FR("n", "n + %d" % a), U("n")),
                     ans, ["croissante", "constante", "on ne peut pas savoir"], "n ÷ (n + %d) &lt; 1 et %s &gt; 0 : %s &lt; %s, la suite est <b>décroissante</b>." % (a, U("n"), U("n+1"), U("n")))
        c, q, L_ = nz(R, -6, 6), R.choice([Fr(1, 2), Fr(1, 3), Fr(2, 3), Fr(3, 4), 2, 3]), R.randint(-5, 5)
        up = (c > 0) == (q > 1)
        ans = "croissante" if up else "décroissante"
        return M("%s = %s. Quel est le sens de variation de (%s) ?" % (U("n"), cqe(c, "(%s)" % fq(q) + S("n") if q.denominator != 1 else fq(q) + S("n"), L_), U("n")),
                 ans, ["décroissante" if up else "croissante", "constante", "ni croissante ni décroissante"],
                 "(%s)ⁿ est %s et le coefficient %s est %s : (%s) est <b>%s</b>." % (fq(q), "croissante" if q > 1 else "décroissante", d(c), "positif" if c > 0 else "négatif", U("n"), ans))

    def s5():
        k = R.choice(["bern", "seuil", "seuil"])
        if k == "bern":
            a, n = R.randint(1, 9), R.randint(5, 40)
            x = Fr(a, 100)
            return M("Inégalité de Bernoulli : pour x &gt; 0 et n entier, (1 + x)ⁿ ⩾ 1 + nx. Quelle minoration de (1 + %s)%s obtient-on ?" % (d(x), S(n)),
                     d(1 + n * x), [d(1 + x), d(n * x), d(1 + n + x), d((1 + x) * n)], "1 + %d × %s = <b>%s</b>." % (n, d(x), d(1 + n * x)))
        q, s = R.choice([2, 3, 5]), R.randint(50, 50000)
        n = 0
        while q ** n < s:
            n += 1
        return M("Quel est le plus petit entier n tel que %d%s ⩾ %s ?" % (q, S("n"), d(s)), d(n), [d(n - 1), d(n + 1), d(n + 2)],
                 "%d%s = %s &lt; %s et %d%s = %s ⩾ %s : <b>n = %d</b>." % (q, S(n - 1), d(q ** (n - 1)), d(s), q, S(n), d(q ** n), d(s), n))

    body = L(["Pour démontrer qu’une propriété P(n) est vraie pour tout n ⩾ n₀ : <b>initialisation</b> (P(n₀) est vraie), puis <b>hérédité</b> (si P(n) est vraie, alors P(n + 1) est vraie).",
              "Dans l’hérédité, on part de %s, on utilise la relation de récurrence et l’hypothèse P(n), puis on arrive à P(n + 1)." % U("n+1"),
              "Pour le sens de variation, on étudie le signe de %s − %s (ou %s ÷ %s si les termes sont positifs)." % (U("n+1"), U("n"), U("n+1"), U("n"))],
             [("Montrer que 2ⁿ ⩾ n + 1 pour tout n ⩾ 0", ["Initialisation : 2⁰ = 1 ⩾ 0 + 1.", "Hérédité : 2ⁿ⁺¹ = 2 × 2ⁿ ⩾ 2(n + 1) = 2n + 2 ⩾ n + 2."], "vrai pour tout n"),
              ("%s = 0, %s = 2%s + 1 : montrer que %s = 2ⁿ − 1" % (U(0), U("n+1"), U("n"), U("n")), ["Initialisation : %s = 0 = 2⁰ − 1." % U(0), "Hérédité : %s = 2(2ⁿ − 1) + 1 = 2ⁿ⁺¹ − 1." % U("n+1")], "P(n) est vraie pour tout n")],
             [["Oublier l’initialisation.", "Sans initialisation, l’hérédité seule ne prouve rien."],
              ["Utiliser P(n + 1) dans la démonstration de l’hérédité.", "On part de P(n) et on démontre P(n + 1)."],
              ["Confondre %s et %s + 1." % (U("n+1"), U("n")), "%s est le terme suivant, pas le terme plus un." % U("n+1")]])
    faq = [("À quoi sert l’initialisation ?", "Elle donne le premier maillon de la chaîne : sans elle, une propriété fausse peut être héréditaire."),
           ("Le raisonnement par récurrence sert-il seulement aux suites ?", "Non : on l’utilise aussi pour des sommes, des inégalités (Bernoulli) ou des divisibilités.")]
    return dict(slug="raisonnement-par-recurrence", dom="F",
                std="Raisonnement par récurrence : initialisation et hérédité ; suites définies par récurrence, sens de variation, sommes et inégalité de Bernoulli",
                title="Raisonnement par récurrence et suites", short="Raisonnement par récurrence",
                meta="Fiches de maths terminale sur le raisonnement par récurrence : calculer des termes, sommes, hérédité, sens de variation et inégalité de Bernoulli. 100 exercices corrigés.",
                kb="Initialisation, puis hérédité", ks="Si P(n) est vraie, alors P(n + 1) l’est aussi", body=body, faq=faq,
                sets=[("Calculer des termes", [(s1, 20)]), ("Sommes démontrées par récurrence", [(s2, 20)]), ("L’hérédité", [(s3, 20)]),
                      ("Sens de variation", [(s4, 20)]), ("Inégalités et seuils", [(s5, 20)])])


# ============================================================ 2. limites de suites
def lim_txt(v):
    return {"+": "+∞", "-": MINUS + "∞", None: "pas de limite"}.get(v, v)


def u_limites_suites(R):
    def s1():
        k = R.choice(["geo", "geo", "pow", "inv"])
        if k == "geo":
            q = R.choice([Fr(1, 2), Fr(3, 4), Fr(-1, 2), Fr(2, 3), Fr(5, 4), Fr(3, 2), 2, 3, -2, -1, 1, Fr(-3, 4), Fr(9, 10), Fr(11, 10)])
            a = nz(R, -5, 5)
            if q > 1:
                ans = "+∞" if a > 0 else MINUS + "∞"
            elif abs(q) < 1:
                ans = "0"
            elif q == 1:
                ans = d(a)
            else:
                ans = "pas de limite"
            qs = "(%s)" % fq(q) if q < 0 or q.denominator != 1 else fq(q)
            return M("Quelle est la limite de %s = %s ?" % (U("n"), cq(a, qs + S("n"))), ans,
                     [x for x in ["0", "+∞", MINUS + "∞", "pas de limite", d(a)] if x != ans],
                     "q = %s : %s. Donc la limite est <b>%s</b>." % (fq(q), "q &gt; 1, qⁿ → +∞" if q > 1 else "−1 &lt; q &lt; 1, qⁿ → 0" if abs(q) < 1 else "q = 1" if q == 1 else "q ⩽ −1, qⁿ n’a pas de limite", ans))
        if k == "pow":
            a, p = nz(R, -6, 6), R.randint(1, 4)
            ans = "+∞" if a > 0 else MINUS + "∞"
            f = R.choice(["n" + (S(p) if p > 1 else ""), "√n"])
            return M("Quelle est la limite de %s = %s ?" % (U("n"), E((a, f))), ans, [x for x in ["0", "+∞", MINUS + "∞", d(a)] if x != ans],
                     "%s → +∞, multiplié par %s : <b>%s</b>." % (f, d(a), ans))
        a, p, c = nz(R, -9, 9), R.randint(1, 3), R.randint(-9, 9)
        return M("Quelle est la limite de %s = %s + %s ?" % (U("n"), d(c), FR(d(a), "n" + (S(p) if p > 1 else ""))), d(c), ["0", "+∞", d(a), d(c + a)],
                 "%s → 0, donc la limite est <b>%s</b>." % (FR(d(a), "n" + (S(p) if p > 1 else "")), d(c)))

    def s2():
        p, q = R.randint(1, 3), R.randint(1, 3)
        a, b, c, e = nz(R, -6, 6), R.randint(-9, 9), nz(R, -6, 6), R.randint(-9, 9)
        num_, den = E((a, pw("n", p)), (b, "")), E((c, pw("n", q)), (e, ""))
        if p == q:
            ans = fq(Fr(a, c))
            why = "même degré : quotient des coefficients dominants %s ÷ %s" % (d(a), d(c))
        elif p < q:
            ans = "0"
            why = "le degré du dénominateur est plus grand"
        else:
            ans = "+∞" if a * c > 0 else MINUS + "∞"
            why = "le degré du numérateur est plus grand ; signe de %s ÷ %s" % (d(a), d(c))
        return M("Quelle est la limite de %s = (%s) ÷ (%s) ?" % (U("n"), num_, den), ans,
                 [x for x in [fq(Fr(a, c)), "0", "+∞", MINUS + "∞", fq(Fr(b, e)) if e else "1", "1"] if x != ans], "On factorise par les termes de plus haut degré : %s, limite <b>%s</b>." % (why, ans))

    def s3():
        k = R.choice(["poly", "poly", "racine", "rac2"])
        if k == "poly":
            a, b, c = nz(R, -5, 5), R.randint(2, 30), R.randint(-9, 9)
            p = R.randint(2, 4)
            ans = "+∞" if a > 0 else MINUS + "∞"
            return M("Forme indéterminée ? Quelle est la limite de %s = %s ?" % (U("n"), E((a, pw("n", p)), (-b * (1 if a > 0 else -1), "n"), (c, ""))), ans,
                     [x for x in ["+∞", MINUS + "∞", "0", d(a)] if x != ans],
                     "On factorise par %s : %s(%s + …) → <b>%s</b>." % (pw("n", p), pw("n", p), d(a), ans))
        if k == "racine":
            a = R.randint(1, 30)
            return M("Quelle est la limite de %s = √(n + %d) − √n ?" % (U("n"), a), "0", ["+∞", "√%d" % a if sq(a) == "√%d" % a else sq(a), "1", "pas de limite"],
                     "Avec la quantité conjuguée : %s = %d ÷ (√(n + %d) + √n) → <b>0</b>." % (U("n"), a, a))
        a, b = R.randint(2, 9), R.randint(1, 20)
        return M("Quelle est la limite de %s = √n − %dn + %d ?" % (U("n"), a, b), MINUS + "∞", ["+∞", "0", d(b)],
                 "%s = n(%s − %d + …) avec %s → 0 : <b>%s∞</b>." % (U("n"), FR("1", "√n"), a, FR("1", "√n"), MINUS))

    def s4():
        k = R.choice(["gend", "gend", "comp", "comp"])
        c, a = R.randint(-9, 9), nz(R, -5, 5)
        if k == "gend":
            f = R.choice(["sin n", "cos n", "(−1)ⁿ"])
            p = R.randint(1, 3)
            return M("Quelle est la limite de %s = %s + %s ?" % (U("n"), d(c), FR(("%s × " % d(a) if a != 1 else "") + f, pw("n", p))), d(c), [d(c + a), "0", "pas de limite"],
                     "|%s| ⩽ 1, donc |%s − %s| ⩽ %s → 0 : théorème des gendarmes, limite <b>%s</b>." % (f, U("n"), d(c), FR(d(abs(a)), pw("n", p)), d(c)))
        b = R.randint(1, 9)
        if a > 0:
            return M("Pour tout n, %s ⩾ %s. Que peut-on dire de la limite de (%s) ?" % (U("n"), E((a, "n²"), (-b, "")), U("n")), "+∞", ["0", d(a), "on ne peut rien dire", MINUS + "∞"],
                     "%s → +∞ et %s est plus grand : théorème de comparaison, limite <b>+∞</b>." % (E((a, "n²"), (-b, "")), U("n")))
        return M("Pour tout n, %s ⩽ %s. Que peut-on dire de la limite de (%s) ?" % (U("n"), E((a, "n²"), (b, "")), U("n")), MINUS + "∞", ["0", d(a), "on ne peut rien dire", "+∞"],
                 "%s → −∞ et %s est plus petit : limite <b>−∞</b>." % (E((a, "n²"), (b, "")), U("n")))

    def s5():
        k = R.choice(["seuil", "seuil", "serie"])
        if k == "seuil":
            q = R.choice([Fr(1, 2), Fr(4, 5), Fr(9, 10), Fr(3, 4), Fr(2, 3), Fr(95, 100)])
            u0 = R.choice([100, 200, 500, 1000, 50, 80])
            s = R.choice([1, 2, 5, 10, 20])
            n = 0
            while u0 * q ** n >= s:
                n += 1
            return M("%s = %d × %s%s. Quel est le plus petit entier n tel que %s &lt; %d ?" % (U("n"), u0, d(q) if q.denominator in (2, 4, 5, 10, 20, 100) else fq(q), S("n"), U("n"), s), d(n),
                     [d(n - 1), d(n + 1), d(n + 2)], "On calcule les termes (ou on utilise un algorithme de seuil) : %s ≈ %s ⩾ %d et %s ≈ %s &lt; %d, donc <b>n = %d</b>."
                     % (U(n - 1), dk(Fr(u0) * q ** (n - 1), 2), s, U(n), dk(Fr(u0) * q ** n, 2), s, n))
        q = R.choice([Fr(1, 2), Fr(1, 3), Fr(2, 3), Fr(1, 4), Fr(3, 4), Fr(1, 5), Fr(-1, 2)])
        a = R.randint(1, 9)
        lim = a / (1 - q)
        return M("Quelle est la limite de la somme %s + %s × %s + %s × %s² + … + %s × %s%s quand n → +∞ ?" % (d(a), d(a), fq(q), d(a), fq(q), d(a), fq(q), S("n")), fq(lim),
                 [fq(a / (1 + q)), fq(a * q / (1 - q)), "+∞", fq(Fr(1, 1 - q))], "Somme géométrique : %s × (1 − qⁿ⁺¹) ÷ (1 − q) → %s ÷ (1 − %s) = <b>%s</b>." % (d(a), d(a), fq(q), fq(lim)))

    body = L(["Si q &gt; 1, qⁿ → +∞ ; si −1 &lt; q &lt; 1, qⁿ → 0 ; si q ⩽ −1, (qⁿ) n’a pas de limite.",
              "Pour un quotient de polynômes en n, on factorise par les termes de plus haut degré.",
              "Théorème de comparaison : si %s ⩾ %s et %s → +∞, alors %s → +∞. Théorème des gendarmes : si %s ⩽ %s ⩽ %s et %s, %s ont la même limite ℓ, alors %s → ℓ." % (U("n"), "v<sub>n</sub>", "v<sub>n</sub>", U("n"), "v<sub>n</sub>", U("n"), "w<sub>n</sub>", "v<sub>n</sub>", "w<sub>n</sub>", U("n"))],
             [("%s = (3n² + 1) ÷ (2n² − n)" % U("n"), ["= n²(3 + 1 ÷ n²) ÷ (n²(2 − 1 ÷ n))"], "limite 3 ÷ 2"),
              ("%s = 2 + sin n ÷ n" % U("n"), ["−1 ÷ n ⩽ sin n ÷ n ⩽ 1 ÷ n", "les deux bornes tendent vers 0"], "limite 2")],
             [["« ∞ − ∞ = 0 »", "C’est une forme indéterminée : on factorise."],
              ["(−2)ⁿ → −∞", "(−2)ⁿ change de signe : pas de limite."],
              ["« Une suite croissante tend vers +∞ »", "Elle peut converger si elle est majorée."]])
    faq = [("Qu’est-ce qu’une forme indéterminée ?", "∞ − ∞, 0 × ∞, ∞ ÷ ∞ et 0 ÷ 0 : on ne peut pas conclure directement, il faut transformer l’écriture."),
           ("Une suite croissante et majorée converge-t-elle ?", "Oui : c’est le théorème de convergence monotone.")]
    return dict(slug="limites-de-suites", dom="F",
                std="Limites de suites : limites de référence, suites géométriques, opérations, formes indéterminées, théorèmes de comparaison et des gendarmes, convergence monotone, algorithme de seuil",
                title="Limites de suites : opérations et théorèmes", short="Limites de suites",
                meta="Fiches de maths terminale sur les limites de suites : suites géométriques, quotients, formes indéterminées, gendarmes, comparaison et seuils. 100 exercices corrigés.",
                kb="qⁿ → 0 si −1 < q < 1", ks="On lève une forme indéterminée en factorisant", body=body, faq=faq,
                sets=[("Limites de référence", [(s1, 20)]), ("Quotients", [(s2, 20)]), ("Formes indéterminées", [(s3, 20)]),
                      ("Comparaison et gendarmes", [(s4, 20)]), ("Seuils et sommes géométriques", [(s5, 20)])])


# ============================================================ 3. limites de fonctions
def u_limites_fonctions(R):
    def s1():
        p, q = R.randint(1, 3), R.randint(1, 3)
        a, b, c, e = nz(R, -6, 6), R.randint(-9, 9), nz(R, -6, 6), R.randint(-9, 9)
        side = R.choice(["+∞", MINUS + "∞"])
        if p == q:
            ans = fq(Fr(a, c))
        elif p < q:
            ans = "0"
        else:
            sgn = a * c * ((-1) ** (p - q) if side != "+∞" else 1)
            ans = "+∞" if sgn > 0 else MINUS + "∞"
        return M("Quelle est la limite en %s de f(x) = (%s) ÷ (%s) ?" % (side, E((a, pw("x", p)), (b, "")), E((c, pw("x", q)), (e, ""))), ans,
                 [x for x in [fq(Fr(a, c)), "0", "+∞", MINUS + "∞", "1"] if x != ans], "On garde les termes de plus haut degré : %s ÷ %s → <b>%s</b>." % (mono(a, p), mono(c, q), ans))

    def s2():
        a, b, c, k = nz(R, -5, 5), R.randint(-9, 9), nz(R, -6, 6), R.choice(["V", "H"])
        if a * c + b == 0:
            return None
        f = "(%s) ÷ (%s)" % (E((a, "x"), (b, "")), E((1, "x"), (-c, "")))
        if k == "V":
            return M("f(x) = %s. Quelle droite est asymptote verticale à la courbe ?" % f, "x = %s" % d(c), ["x = %s" % d(-c), "y = %s" % d(a), "x = %s" % fq(Fr(-b, a))],
                     "Le dénominateur s’annule en %s et pas le numérateur : asymptote <b>x = %s</b>." % (d(c), d(c)))
        return M("f(x) = %s. Quelle droite est asymptote horizontale en +∞ ?" % f, "y = %s" % d(a), ["y = %s" % d(b), "x = %s" % d(c), "y = 0", "y = %s" % fq(Fr(-b, c))],
                 "f(x) → %s quand x → +∞ : asymptote <b>y = %s</b>." % (d(a), d(a)))

    def s3():
        a, b, c = nz(R, -5, 5), R.randint(-9, 9), nz(R, -6, 6)
        nc = a * c + b
        if nc == 0:
            return None
        side = R.choice(["+", "-"])
        sgn = nc * (1 if side == "+" else -1)
        ans = "+∞" if sgn > 0 else MINUS + "∞"
        return M("Quelle est la limite de f(x) = (%s) ÷ (%s) quand x → %s avec x %s %s ?" % (E((a, "x"), (b, "")), E((1, "x"), (-c, "")), d(c), "&gt;" if side == "+" else "&lt;", d(c)), ans,
                 [x for x in ["+∞", MINUS + "∞", "0", d(a), d(nc)] if x != ans],
                 "Le numérateur tend vers %s, le dénominateur vers 0 %s : <b>%s</b>." % (d(nc), "par valeurs positives" if side == "+" else "par valeurs négatives", ans))

    def s4():
        k = R.choice(["exn", "xne", "xe", "ex1", "lnx"])
        n, a = R.randint(1, 5), nz(R, -5, 5)
        if k == "exn":
            ans = "+∞" if a > 0 else MINUS + "∞"
            return M("Quelle est la limite en +∞ de %s ÷ %s ?" % (E((a, "e" + S("x"))), pw("x", n)), ans, [x for x in ["0", "+∞", MINUS + "∞", "1"] if x != ans],
                     "Croissances comparées : eˣ ÷ xⁿ → +∞ ; avec le facteur %s : <b>%s</b>." % (d(a), ans))
        if k == "xne":
            return M("Quelle est la limite en +∞ de %s ?" % E((a, pw("x", n) + "e" + S(MINUS + "x"))), "0", ["+∞", MINUS + "∞", d(a)],
                     "xⁿe⁻ˣ = xⁿ ÷ eˣ → 0 (croissances comparées) : <b>0</b>.")
        if k == "xe":
            return M("Quelle est la limite en −∞ de %s ?" % E((a, pw("x", n) + "e" + S("x"))), "0", ["+∞", MINUS + "∞", d(a)],
                     "En −∞, xⁿeˣ → 0 (croissances comparées) : <b>0</b>.")
        if k == "ex1":
            return M("Quelle est la limite en 0 de (e%s − 1) ÷ x ?" % S("%sx" % (d(a) if a not in (1, -1) else ("" if a == 1 else MINUS))), d(a), ["0", "1", "+∞"],
                     "C’est le nombre dérivé de x ↦ e%s en 0 : <b>%s</b>." % (S("%sx" % (d(a) if a not in (1, -1) else ("" if a == 1 else MINUS))), d(a)))
        return M("Quelle est la limite en +∞ de %s − %s ?" % (E((a, "e" + S("x"))), pw("x", n + 1)), "+∞" if a > 0 else MINUS + "∞", ["0", "+∞" if a < 0 else MINUS + "∞", "forme indéterminée"],
                 "eˣ l’emporte sur toute puissance de x : <b>%s</b>." % ("+∞" if a > 0 else MINUS + "∞"))

    def s5():
        k = R.choice(["frac", "frac", "x2", "inv"])
        if k == "frac":
            a, b, c, e = nz(R, -6, 6), R.randint(-9, 9), nz(R, -6, 6), R.randint(-9, 9)
            ans = "e" + S(fq(Fr(a, c))) if Fr(a, c) != 1 else "e"
            if Fr(a, c) == 0:
                return None
            return M("Quelle est la limite en +∞ de e%s ?" % S("(%s) ÷ (%s)" % (E((a, "x"), (b, "")), E((c, "x"), (e, "")))), ans,
                     ["e" + S(fq(Fr(b, e))) if e and Fr(b, e) not in (0, 1) else "1", "+∞", "0", "e" + S(fq(Fr(c, a))) if Fr(c, a) != 1 else "e"],
                     "L’exposant tend vers %s ÷ %s ; par composition, limite <b>%s</b>." % (d(a), d(c), ans))
        if k == "x2":
            a = R.randint(1, 9)
            return M("Quelle est la limite en +∞ de e%s ?" % S("%s − x²" % d(a)), "0", ["+∞", "e" + S(a), "1"], "%d − x² → −∞ et eʸ → 0 en −∞ : <b>0</b>." % a)
        a = R.randint(2, 9)
        return M("Quelle est la limite en +∞ de e%s ?" % S(FR(str(a), "x")), "1", ["0", "+∞", "e" + S(a)], "%d ÷ x → 0 et e⁰ = 1 : <b>1</b>." % a)

    body = L(["En ±∞, une fonction rationnelle a la même limite que le quotient de ses termes de plus haut degré.",
              "Si f(x) → ±∞ quand x → a, la droite x = a est <b>asymptote verticale</b> ; si f(x) → ℓ en ±∞, la droite y = ℓ est <b>asymptote horizontale</b>.",
              "Croissances comparées : eˣ ÷ xⁿ → +∞ en +∞ et xⁿeˣ → 0 en −∞. Composition : si u(x) → b et g(y) → c quand y → b, alors g(u(x)) → c."],
             [("lim en 2⁺ de (x + 1) ÷ (x − 2)", ["numérateur → 3", "dénominateur → 0⁺"], "+∞"),
              ("lim en +∞ de x³e⁻ˣ", ["= x³ ÷ eˣ", "croissances comparées"], "0")],
             [["« (x + 1) ÷ (x − 2) → +∞ en 2 » sans préciser le côté", "En 2⁻ la limite est −∞."],
              ["« eˣ ÷ x² → 0 »", "L’exponentielle l’emporte : → +∞."],
              ["Asymptote horizontale y = 0 pour (3x + 1) ÷ (x − 2)", "La limite est 3 : y = 3."]])
    faq = [("Comment trouver une asymptote verticale ?", "On cherche les valeurs qui annulent le dénominateur sans annuler le numérateur, et on étudie les limites à gauche et à droite."),
           ("Que dit le théorème des croissances comparées ?", "En +∞, l’exponentielle l’emporte sur toute puissance de x, et toute puissance de x l’emporte sur le logarithme.")]
    return dict(slug="limites-de-fonctions", dom="F",
                std="Limites de fonctions : limite finie ou infinie en un point et en l’infini, asymptotes, opérations, composition, croissances comparées de l’exponentielle et des puissances",
                title="Limites de fonctions et asymptotes", short="Limites de fonctions",
                meta="Fiches de maths terminale sur les limites de fonctions : fonctions rationnelles, asymptotes, limites à gauche et à droite, croissances comparées et composition. 100 exercices corrigés.",
                kb="eˣ l’emporte sur xⁿ en +∞", ks="Asymptote verticale x = a, horizontale y = ℓ", body=body, faq=faq,
                sets=[("Limites en l’infini", [(s1, 20)]), ("Asymptotes", [(s2, 20)]), ("Limites en un point", [(s3, 20)]),
                      ("Croissances comparées", [(s4, 20)]), ("Composition avec l’exponentielle", [(s5, 20)])])


# ============================================================ 4. continuité
def u_continuite(R):
    def s1():
        a, b, c = R.randint(-6, 6), nz(R, -5, 5), R.randint(-3, 4)
        k = c * c + a - b * c
        return M("f(x) = x² %s si x &lt; %s et f(x) = %s si x ⩾ %s. Pour quelle valeur de k la fonction f est-elle continue en %s ?" % (
            ("+ " + d(a)) if a >= 0 else ("− " + d(-a)), d(c), E((b, "x"), (1, "k")), d(c), d(c)), "k = %s" % d(k),
                 ["k = %s" % d(c * c + a), "k = %s" % d(k + b), "k = %s" % d(-k), "k = %s" % d(c * c - a - b * c)],
                 "Il faut %s² %s = %s × %s + k, donc <b>k = %s</b>." % (par(c), ("+ " + d(a)) if a >= 0 else ("− " + d(-a)), d(b), par(c), d(k)))

    def s2():
        xs = sorted(R.sample(range(-6, 8), 3))
        ys = [R.randint(-8, 8) for _ in range(3)]
        if not ((ys[0] < ys[1] > ys[2]) or (ys[0] > ys[1] < ys[2])):
            return None
        kk = R.randint(-8, 8)
        cnt = sum(1 for i in range(2) if min(ys[i], ys[i + 1]) < kk < max(ys[i], ys[i + 1]))
        if kk in ys:
            return None
        tab = vtab([d(x) for x in xs], ys)
        return M("f est continue sur [%s ; %s] et voici son tableau de variations. Combien de solutions l’équation f(x) = %s a-t-elle sur cet intervalle ?%s" % (d(xs[0]), d(xs[2]), d(kk), tab),
                 d(cnt), [d(x) for x in (0, 1, 2, 3) if x != cnt],
                 "Sur chaque intervalle où f est strictement monotone, on applique le corollaire du théorème des valeurs intermédiaires : <b>%d solution%s</b>." % (cnt, "s" if cnt > 1 else ""))

    def s3():
        N = R.choice([n for n in range(2, 90) if int(math.isqrt(n)) ** 2 != n])
        a = int(math.isqrt(N))
        lo, hi = Fr(a), Fr(a + 1)
        steps = R.randint(1, 2)
        for _ in range(steps):
            m = (lo + hi) / 2
            if m * m < N:
                lo = m
            else:
                hi = m
        ans = "[%s ; %s]" % (d(lo), d(hi))
        m1 = (Fr(a) + Fr(a + 1)) / 2
        wrong = ["[%s ; %s]" % (d(a), d(m1)), "[%s ; %s]" % (d(m1), d(a + 1)), "[%s ; %s]" % (d(a), d(a + 1)), "[%s ; %s]" % (d(lo - (hi - lo)), d(lo))]
        return M("On cherche √%d par dichotomie avec f(x) = x² − %d, en partant de [%d ; %d]. Quel intervalle obtient-on après %d étape%s ?" % (N, N, a, a + 1, steps, "s" if steps > 1 else ""),
                 ans, wrong, "On regarde le signe de f au milieu à chaque étape : <b>%s</b>." % ans)

    def s4():
        p, k = R.randint(1, 6), R.randint(3, 60)
        f = lambda x: x ** 3 + p * x - k
        x = 0.0
        while f(x + 0.1) < 0:
            x += 0.1
        lo = Fr(round(x * 10), 10)
        ans = "[%s ; %s]" % (d(lo), d(lo + Fr(1, 10)))
        return M("L’équation x³ + %dx = %d a une unique solution α (f : x ↦ x³ + %dx est strictement croissante). Quel encadrement d’amplitude 0,1 est correct ?" % (p, k, p),
                 ans, ["[%s ; %s]" % (d(lo + Fr(1, 10)), d(lo + Fr(2, 10))), "[%s ; %s]" % (d(lo - Fr(1, 10)), d(lo)), "[%s ; %s]" % (d(lo + 1), d(lo + Fr(11, 10)))],
                 "f(%s) &lt; %d et f(%s) &gt; %d : <b>%s</b>." % (d(lo), k, d(lo + Fr(1, 10)), k, ans))

    def s5():
        k = R.choice(["lin", "lin", "rac"])
        if k == "lin":
            a, b = R.choice([Fr(1, 2), Fr(1, 3), Fr(2, 3), Fr(3, 4), Fr(1, 4), Fr(4, 5)]), R.randint(1, 12)
            l = b / (1 - a)
            return M("%s = %s %s + %d converge vers ℓ. La fonction x ↦ %sx + %d est continue. Combien vaut ℓ ?" % (U("n+1"), fq(a), U("n"), b, fq(a), b), "ℓ = %s" % fq(l),
                     ["ℓ = %s" % fq(b / (1 + a)), "ℓ = %d" % b, "ℓ = %s" % fq(a * b), "ℓ = 0"], "ℓ = %sℓ + %d ⇔ (1 − %s)ℓ = %d ⇔ <b>ℓ = %s</b>." % (fq(a), b, fq(a), b, fq(l)))
        r = R.randint(2, 9)
        a = R.randint(1, r - 1)
        b = r * r - a * r
        return M("%s = √(%d%s + %d) converge vers ℓ ⩾ 0. Combien vaut ℓ ?" % (U("n+1"), a, U("n"), b), "ℓ = %d" % r, ["ℓ = %d" % (-(r - a)) if r != a else "ℓ = 0", "ℓ = √%d" % b, "ℓ = %d" % (r + 1)],
                 "ℓ = √(%dℓ + %d) ⇒ ℓ² − %dℓ − %d = 0, racines %d et %s ; ℓ ⩾ 0 : <b>ℓ = %d</b>." % (a, b, a, b, r, d(a - r), r))

    body = L(["f est continue en a si lim f(x) = f(a) quand x → a. Les fonctions usuelles sont continues sur leur ensemble de définition.",
              "<b>Théorème des valeurs intermédiaires</b> : si f est continue sur [a ; b], tout réel k entre f(a) et f(b) a au moins un antécédent. Si de plus f est strictement monotone, il est unique.",
              "Si %s = f(%s) converge vers ℓ et f est continue en ℓ, alors <b>ℓ = f(ℓ)</b>." % (U("n+1"), U("n"))],
             [("x³ + x = 5 sur [1 ; 2]", ["f continue et strictement croissante", "f(1) = 2 &lt; 5 &lt; f(2) = 10"], "une unique solution"),
              ("%s = 0,5%s + 3 converge" % (U("n+1"), U("n")), ["ℓ = 0,5ℓ + 3", "0,5ℓ = 3"], "ℓ = 6")],
             [["Appliquer le TVI à une fonction non continue.", "La continuité est indispensable."],
              ["Oublier la stricte monotonie pour l’unicité.", "Sans elle, il peut y avoir plusieurs solutions."],
              ["Choisir la mauvaise moitié en dichotomie.", "On garde la moitié où f change de signe."]])
    faq = [("Le TVI donne-t-il la valeur de la solution ?", "Non, seulement son existence. On l’encadre ensuite par dichotomie ou à la calculatrice."),
           ("Une fonction dérivable est-elle continue ?", "Oui. La réciproque est fausse (valeur absolue en 0).")]
    return dict(slug="continuite-et-valeurs-intermediaires", dom="F",
                std="Continuité : fonction continue en un point et sur un intervalle, théorème des valeurs intermédiaires et cas strictement monotone, dichotomie, image d’une suite convergente par une fonction continue",
                title="Continuité et théorème des valeurs intermédiaires", short="Continuité et TVI",
                meta="Fiches de maths terminale sur la continuité : fonctions par morceaux, théorème des valeurs intermédiaires, dichotomie, encadrements et suites convergentes. 100 exercices corrigés.",
                kb="Continue et strictement monotone : une seule solution", ks="Si u(n+1) = f(u(n)) → ℓ et f continue, ℓ = f(ℓ)", body=body, faq=faq,
                sets=[("Continuité en un point", [(s1, 20)]), ("Nombre de solutions", [(s2, 20)]), ("Dichotomie", [(s3, 20)]),
                      ("Encadrer une solution", [(s4, 20)]), ("Suites et fonctions continues", [(s5, 20)])])


def par(x):
    return "(%s)" % d(x) if Fr(x) < 0 else d(x)


# ============================================================ 5. dérivation et convexité
def u_convexite(R):
    def s1():
        k = R.choice(["pow", "pow", "rac", "exp", "exp2"])
        a, b = nz(R, -6, 6), R.randint(-9, 9)
        u = E((a, "x"), (b, ""))
        if k == "pow":
            n = R.randint(2, 6)
            ans = "%s(%s)%s" % (d(n * a), u, S(n - 1) if n > 2 else "")
            return M("Dérive f(x) = (%s)%s." % (u, S(n)), ans, ["%s(%s)%s" % (d(n), u, S(n - 1) if n > 2 else ""), "%s(%s)%s" % (d(a) if a != 1 else d(n + 1), u, S(n - 1) if n > 2 else ""), "%s(%s)%s" % (d(n * a), u, S(n)), "%s(%s)%s" % (d(n * a), u, S(n - 2) if n > 3 else "" if n == 3 else "")],
                     "(uⁿ)′ = n u′ uⁿ⁻¹ avec u′ = %s : <b>%s</b>." % (d(a), ans))
        if k == "rac":
            if a < 0:
                a = -a
            u = E((a, "x"), (b, ""))
            ans = "%s ÷ (2√(%s))" % (d(a), u)
            return M("Dérive f(x) = √(%s) sur l’intervalle où %s &gt; 0." % (u, u), ans, ["1 ÷ (2√(%s))" % u, "%s ÷ √(%s)" % (d(a), u), "%s√(%s)" % (d(a), u)],
                     "(√u)′ = u′ ÷ (2√u) avec u′ = %s : <b>%s</b>." % (d(a), ans))
        if k == "exp":
            ans = "%se%s" % (d(a) if a not in (1, -1) else ("" if a == 1 else MINUS), S(u))
            return M("Dérive f(x) = e%s." % S(u), ans, ["e" + S(u), "%se%s" % (d(b) if b not in (0, 1) else "2", S(u)), "%se%s" % (d(a) if a not in (1, -1) else "", S(E((a, "x"), (b - 1, ""))))],
                     "(eᵘ)′ = u′eᵘ avec u′ = %s : <b>%s</b>." % (d(a), ans))
        c = nz(R, -4, 4)
        u2 = E((c, "x²"), (b, ""))
        ans = "%se%s" % (E((2 * c, "x")), S(u2))
        return M("Dérive f(x) = e%s." % S(u2), ans, ["e" + S(u2), "%se%s" % (E((c, "x")), S(u2)), "%se%s" % (E((2 * c, "x")), S(E((2 * c, "x"))))],
                 "u′ = %s, donc f′(x) = <b>%s</b>." % (E((2 * c, "x")), ans))

    def cubic():
        a, b, c, e = nz(R, -4, 4), R.randint(-9, 9), R.randint(-9, 9), R.randint(-9, 9)
        return a, b, c, e, poly({3: a, 2: b, 1: c, 0: e})

    def s2():
        a, b, c, e, f = cubic()
        ans = E((6 * a, "x"), (2 * b, ""))
        return M("f(x) = %s. Calcule f″(x)." % f, ans, [E((3 * a, "x²"), (2 * b, "x"), (c, "")), E((6 * a, "x"), (2 * b + c, "")) if c else E((6 * a, "x²"), (2 * b, "")), E((3 * a, "x"), (2 * b, "")), E((6 * a, "x"), (b, ""))],
                 "f′(x) = %s, puis f″(x) = <b>%s</b>." % (E((3 * a, "x²"), (2 * b, "x"), (c, "")), ans))

    def s3():
        a, b, c, e, f = cubic()
        x0 = Fr(-b, 3 * a)
        conv = "[%s ; +∞[" % fq(x0) if a > 0 else "]−∞ ; %s]" % fq(x0)
        conc = "]−∞ ; %s]" % fq(x0) if a > 0 else "[%s ; +∞[" % fq(x0)
        return M("f(x) = %s. Sur quel intervalle f est-elle convexe ?" % f, conv, [conc, "ℝ", "[%s ; +∞[" % fq(-x0) if x0 else "]−∞ ; 1]"],
                 "f″(x) = %s est positif sur <b>%s</b> : f y est convexe." % (E((6 * a, "x"), (2 * b, "")), conv))

    def s4():
        k = R.choice(["cub", "cub", "exp"])
        if k == "cub":
            a, b, c, e, f = cubic()
            x0 = Fr(-b, 3 * a)
            y0 = a * x0 ** 3 + b * x0 ** 2 + c * x0 + e
            return M("f(x) = %s. Quelle est l’abscisse du point d’inflexion de la courbe ?" % f, "x = %s" % fq(x0), ["x = %s" % fq(-x0) if x0 else "x = 1", "x = %s" % fq(Fr(-b, a)), "x = %s" % fq(Fr(-c, 3 * a)) if c else "x = 2", "x = %s" % fq(Fr(-b, 6 * a))],
                     "f″(x) = %s s’annule en changeant de signe en <b>x = %s</b> (point (%s ; %s))." % (E((6 * a, "x"), (2 * b, "")), fq(x0), fq(x0), fq(y0)))
        a = nz(R, -5, 5)
        x0 = -2 * Fr(1, a) if False else Fr(-2, a)
        return M("f(x) = xe%s. f″(x) = (%s)e%s. En quelle abscisse la courbe a-t-elle un point d’inflexion ?" % (S(E((a, "x"))), E((a * a, "x"), (2 * a, "")), S(E((a, "x")))), "x = %s" % fq(x0),
                 ["x = %s" % fq(-x0), "x = %s" % fq(Fr(-1, a)), "x = 0"], "%s = 0 ⇔ <b>x = %s</b>, et f″ change de signe." % (E((a * a, "x"), (2 * a, "")), fq(x0)))

    def s5():
        k = R.choice(["tan", "tan", "pos"])
        a, b, c = nz(R, -3, 3), R.randint(-6, 6), R.randint(-6, 6)
        x0 = R.randint(-3, 3)
        f = P2(a, b, c)
        fx, dfx = a * x0 * x0 + b * x0 + c, 2 * a * x0 + b
        if k == "tan":
            ans = "y = %s" % E((dfx, "x"), (fx - dfx * x0, ""))
            return M("f(x) = %s. Quelle est l’équation de la tangente en %s ?" % (f, d(x0)), ans,
                     ["y = %s" % E((dfx, "x"), (fx, "")), "y = %s" % E((fx, "x"), (dfx - fx * x0, "")), "y = %s" % E((dfx, "x"), (fx + dfx * x0, "")), "y = %s" % E((2 * a, "x"), (fx, ""))],
                     "y = f′(%s)(x − %s) + f(%s) avec f(%s) = %s et f′(%s) = %s : <b>%s</b>." % (d(x0), par(x0), d(x0), d(x0), d(fx), d(x0), d(dfx), ans))
        ans = "au-dessus de ses tangentes" if a > 0 else "en dessous de ses tangentes"
        return M("f(x) = %s. Quelle est la position de la courbe de f par rapport à ses tangentes ?" % f, ans,
                 ["en dessous de ses tangentes" if a > 0 else "au-dessus de ses tangentes", "elle coupe toutes ses tangentes", "on ne peut pas savoir"],
                 "f″(x) = %s %s 0 : f est %s, donc la courbe est <b>%s</b>." % (d(2 * a), "&gt;" if a > 0 else "&lt;", "convexe" if a > 0 else "concave", ans))

    body = L(["Dérivée d’une composée : (g(u(x)))′ = u′(x) × g′(u(x)). Ainsi (uⁿ)′ = nu′uⁿ⁻¹, (√u)′ = u′ ÷ (2√u), (eᵘ)′ = u′eᵘ.",
              "f est <b>convexe</b> sur I si f″ ⩾ 0 sur I (f′ croissante) : la courbe est au-dessus de ses tangentes. Elle est <b>concave</b> si f″ ⩽ 0.",
              "Un <b>point d’inflexion</b> est un point où la courbe traverse sa tangente : f″ s’y annule en changeant de signe."],
             [("f(x) = (3x − 1)⁴", ["u = 3x − 1, u′ = 3"], "f′(x) = 12(3x − 1)³"),
              ("f(x) = x³ − 6x² + 1", ["f″(x) = 6x − 12", "f″ change de signe en 2"], "convexe sur [2 ; +∞[, inflexion en x = 2")],
             [["(e³ˣ)′ = e³ˣ", "Il manque u′ = 3 : 3e³ˣ."],
              ["« f″(a) = 0 donc point d’inflexion »", "Il faut aussi un changement de signe (x⁴ en 0 n’en a pas)."],
              ["Confondre convexe et croissante.", "Convexe : f′ croissante, pas f."]])
    faq = [("Comment savoir si une fonction est convexe ?", "On calcule f″ et on étudie son signe : f″ ⩾ 0 sur I signifie f convexe sur I."),
           ("À quoi sert la convexité ?", "Elle donne des inégalités : une fonction convexe est au-dessus de ses tangentes, par exemple eˣ ⩾ x + 1.")]
    return dict(slug="derivation-et-convexite", dom="F",
                std="Dérivation : dérivée d’une fonction composée, dérivée seconde ; convexité, concavité, position par rapport aux tangentes et points d’inflexion",
                title="Dérivée d’une composée, dérivée seconde et convexité", short="Dérivation et convexité",
                meta="Fiches de maths terminale sur la dérivation et la convexité : dérivée d’une composée, dérivée seconde, intervalles de convexité, points d’inflexion et tangentes. 100 exercices corrigés.",
                kb="f″ ⩾ 0 : f est convexe", ks="(g(u))′ = u′ × g′(u)", body=body, faq=faq,
                sets=[("Dérivée d’une composée", [(s1, 20)]), ("Dérivée seconde", [(s2, 20)]), ("Convexité", [(s3, 20)]),
                      ("Points d’inflexion", [(s4, 20)]), ("Tangentes et position", [(s5, 20)])])


# ============================================================ 6. logarithme népérien
def lnf(n):
    return "ln %s" % d(n) if Fr(n) >= 0 else "ln(%s)" % d(n)


def u_logarithme(R):
    def lc(p, q):
        return E((p, "ln 2"), (q, "ln 3"))

    def s1():
        p, q = R.randint(-4, 5), R.randint(-3, 4)
        if p == 0 and q == 0:
            return None
        v = Fr(2) ** p * Fr(3) ** q
        if v.denominator == 1 and v.numerator > 1000:
            return None
        ans = lc(p, q)
        return M("Écris %s en fonction de ln 2 et ln 3." % ("ln %s" % fq(v) if v.denominator != 1 else lnf(v)), ans,
                 [lc(q, p), lc(p + 1, q) if p + 1 else lc(p, q + 1), lc(-p, -q), lc(p, -q) if q else lc(p - 1, q)],
                 "%s = 2%s × 3%s ; ln(ab) = ln a + ln b et ln(aⁿ) = n ln a : <b>%s</b>." % (fq(v), S(ssub(p)), S(ssub(q)), ans))

    def s2():
        k = R.choice(["ln", "ln", "ln0", "exp", "exp"])
        a, b = R.randint(1, 5), nz(R, -9, 9)
        lin_ = E((a, "x"), (b, ""))

        def sol(top):
            """x = (top − b) ÷ a"""
            t = "%s %s %s" % (top, MINUS if b > 0 else "+", d(abs(b)))
            return "x = " + (t if a == 1 else "(%s) ÷ %d" % (t, a))

        def sol2(top):
            t = "%s %s %s" % (top, "+" if b > 0 else MINUS, d(abs(b)))
            return "x = " + (t if a == 1 else "(%s) ÷ %d" % (t, a))
        if k == "ln0":
            x = Fr(1 - b, a)
            return M("Résous ln(%s) = 0." % lin_, "x = %s" % fq(x), ["x = %s" % fq(Fr(-b, a)), "x = %s" % fq(Fr(1 + b, a)), "pas de solution"],
                     "ln X = 0 ⇔ X = 1 : %s = 1 ⇔ <b>x = %s</b>." % (lin_, fq(x)))
        if k == "ln":
            c = nz(R, -3, 4)
            ec = "e" + (S(ssub(c)) if c != 1 else "")
            ans = sol(ec)
            return M("Résous ln(%s) = %s." % (lin_, d(c)), ans, [sol(d(c)), sol2(ec), "x = ln %d" % c if c > 0 else "pas de solution", "x = %s" % ec],
                     "ln X = %s ⇔ X = %s : %s = %s, donc <b>%s</b>." % (d(c), ec, lin_, ec, ans))
        kk = R.randint(2, 30)
        ans = sol("ln %d" % kk)
        return M("Résous e%s = %d." % (S(lin_), kk), ans, [sol(d(kk)), sol2("ln %d" % kk), "x = e" + S(kk), "x = ln %d" % kk if b else "x = %d" % kk],
                 "eˣ = k ⇔ x = ln k : %s = ln %d, donc <b>%s</b>." % (lin_, kk, ans))

    def s3():
        k = R.choice(["lnk", "lnk", "aff"])
        if k == "lnk":
            c = R.randint(-4, 5)
            op = R.choice(["&lt;", "&gt;", "⩽", "⩾"])
            ec = "e" + S(ssub(c)) if c not in (0, 1) else ("1" if c == 0 else "e")
            if op in ("&lt;", "⩽"):
                ans = "]0 ; %s%s" % (ec, "[" if op == "&lt;" else "]")
                w = ["]−∞ ; %s%s" % (ec, "[" if op == "&lt;" else "]"), "]%s ; +∞[" % ec, "]0 ; %s%s" % (d(c) if c > 0 else "1", "[" if op == "&lt;" else "]")]
            else:
                ans = "%s%s ; +∞[" % ("]" if op == "&gt;" else "[", ec)
                w = ["]0 ; %s]" % ec, "%s%s ; +∞[" % ("]" if op == "&gt;" else "[", d(c) if c > 0 else "2"), "]0 ; +∞["]
            return M("Résous ln x %s %s sur ]0 ; +∞[." % (op, d(c)), ans, w, "ln est strictement croissante et ln x = %s ⇔ x = %s : <b>S = %s</b>." % (d(c), ec, ans))
        a, b = R.randint(1, 6), R.randint(-9, 9)
        x0, x1 = Fr(-b, a), Fr(1 - b, a)
        ans = "[%s ; +∞[" % fq(x1)
        return M("Résous ln(%s) ⩾ 0." % E((a, "x"), (b, "")), ans, ["]%s ; +∞[" % fq(x0), "]%s ; %s]" % (fq(x0), fq(x1)), "[%s ; +∞[" % fq(Fr(-1 - b, a))],
                 "ln X ⩾ 0 ⇔ X ⩾ 1 : %s ⩾ 1 ⇔ x ⩾ %s, ce qui assure aussi %s &gt; 0 : <b>S = %s</b>." % (E((a, "x"), (b, "")), fq(x1), E((a, "x"), (b, "")), ans))

    def s4():
        k = R.choice(["aff", "aff", "xln", "u2", "lnsq"])
        a, b = nz(R, -6, 6), R.randint(-9, 9)
        if k == "aff":
            if abs(a) < 2:
                return None
            u = E((a, "x"), (b, ""))
            ans = "%s ÷ (%s)" % (d(a), u)
            return M("Dérive f(x) = ln(%s) sur l’intervalle où %s &gt; 0." % (u, u), ans, ["1 ÷ (%s)" % u, "%s ln(%s)" % (d(a), u), "%s ÷ x" % d(a)],
                     "(ln u)′ = u′ ÷ u avec u′ = %s : <b>%s</b>." % (d(a), ans))
        if k == "xln":
            c = nz(R, -5, 5)
            ans = "%s(ln x + 1)" % (d(c) if c not in (1, -1) else ("" if c == 1 else MINUS)) if c != 1 else "ln x + 1"
            return M("Dérive f(x) = %s sur ]0 ; +∞[." % E((c, "x ln x")), ans, ["%s ÷ x" % d(c), E((c, "ln x")), E((c, "x")) + " + ln x"],
                     "(uv)′ = u′v + uv′ : ln x + x × (1 ÷ x) = ln x + 1, puis × %s : <b>%s</b>." % (d(c), ans))
        if k == "u2":
            c = R.randint(1, 20)
            ans = "2x ÷ (x² + %d)" % c
            return M("Dérive f(x) = ln(x² + %d)." % c, ans, ["1 ÷ (x² + %d)" % c, "2x ln(x² + %d)" % c, "2 ÷ x"], "u = x² + %d, u′ = 2x : <b>%s</b>." % (c, ans))
        c = nz(R, -5, 5)
        ans = "%s ln x ÷ x" % d(2 * c)
        return M("Dérive f(x) = %s(ln x)² sur ]0 ; +∞[." % (d(c) if c not in (1, -1) else ("" if c == 1 else MINUS)), ans, ["%s ÷ x" % d(2 * c), "%s ln x" % d(2 * c), "%s ÷ x²" % d(c)],
                 "(u²)′ = 2u′u avec u = ln x : <b>%s</b>." % ans)

    def s5():
        k = R.choice(["seuil", "seuil", "lim", "lim"])
        if k == "seuil":
            t = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 15])
            m = R.choice([2, 3, 10])
            q = 1 + Fr(t, 100)
            n = math.ceil(math.log(m) / math.log(float(q)) - 1e-12)
            return M("Un capital augmente de %d %% par an. À partir de combien d’années aura-t-il été multiplié par %d ?" % (t, m), "%d ans" % n,
                     ["%d ans" % (n - 1), "%d ans" % (n + 1), "%d ans" % math.ceil(100 * (m - 1) / t) if math.ceil(100 * (m - 1) / t) != n else "%d ans" % (n + 2)],
                     "%s%s ⩾ %d ⇔ n ⩾ ln %d ÷ ln %s ≈ %s : <b>%d ans</b>." % (d(q), S("n"), m, m, d(q), dk(Fr(math.log(m) / math.log(float(q))), 2), n))
        kk = R.choice(["lnx_x", "xlnx", "lnx_xn", "ln_inf", "ln0"])
        n = R.randint(2, 5)
        a = nz(R, -5, 5)
        if kk == "lnx_x":
            return M("Quelle est la limite en +∞ de %s ln x ÷ x ?" % (d(a) if a not in (1, -1) else ("" if a == 1 else MINUS)), "0", ["+∞", MINUS + "∞", d(a)], "Croissances comparées : ln x ÷ x → 0 : <b>0</b>.")
        if kk == "xlnx":
            return M("Quelle est la limite en 0 (x &gt; 0) de %s ?" % E((a, pw("x", n) + " ln x")), "0", [MINUS + "∞", "+∞", d(a)], "Croissances comparées : xⁿ ln x → 0 en 0 : <b>0</b>.")
        if kk == "lnx_xn":
            return M("Quelle est la limite en +∞ de ln x ÷ %s ?" % pw("x", n), "0", ["+∞", "1", MINUS + "∞"], "Toute puissance de x l’emporte sur ln x : <b>0</b>.")
        if kk == "ln_inf":
            ans = "+∞" if a > 0 else MINUS + "∞"
            return M("Quelle est la limite en +∞ de %s ln x %s %d ?" % (d(a) if a not in (1, -1) else ("" if a == 1 else MINUS), "+" if n > 0 else "−", n), ans, ["0", d(n), "+∞" if a < 0 else MINUS + "∞"],
                     "ln x → +∞ : <b>%s</b>." % ans)
        ans = MINUS + "∞" if a > 0 else "+∞"
        return M("Quelle est la limite en 0 (x &gt; 0) de %s ln x + %d ?" % (d(a) if a not in (1, -1) else ("" if a == 1 else MINUS), n), ans, ["0", d(n), "+∞" if a > 0 else MINUS + "∞"],
                 "ln x → −∞ en 0 : <b>%s</b>." % ans)

    body = L(["ln est la fonction réciproque de exp : pour x &gt; 0, y = ln x ⇔ x = eʸ. ln 1 = 0 et ln e = 1.",
              "ln(ab) = ln a + ln b ; ln(a ÷ b) = ln a − ln b ; ln(aⁿ) = n ln a ; ln(1 ÷ a) = −ln a.",
              "ln est strictement croissante sur ]0 ; +∞[, (ln x)′ = 1 ÷ x et (ln u)′ = u′ ÷ u. ln x ÷ x → 0 en +∞ et x ln x → 0 en 0."],
             [("ln(2x − 1) = 3", ["2x − 1 = e³", "x = (e³ + 1) ÷ 2"], "x = (e³ + 1) ÷ 2"),
              ("1,05ⁿ ⩾ 2", ["n ln 1,05 ⩾ ln 2", "n ⩾ ln 2 ÷ ln 1,05 ≈ 14,2"], "n = 15")],
             [["ln(a + b) = ln a + ln b", "C’est ln(ab) = ln a + ln b."],
              ["Oublier le domaine : ln(x − 3) existe pour x &gt; 3 seulement.", "On résout toujours sur l’ensemble de définition."],
              ["n ln q ⩾ ln 2 avec 0 &lt; q &lt; 1 : diviser sans changer le sens.", "ln q &lt; 0 : on change le sens de l’inégalité."]])
    faq = [("Pourquoi ln transforme-t-il les produits en sommes ?", "Parce que exp transforme les sommes en produits : eᵃ⁺ᵇ = eᵃ × eᵇ, et ln est sa réciproque."),
           ("À quoi sert ln dans les problèmes de seuil ?", "Il permet de résoudre qⁿ ⩾ k : n ln q ⩾ ln k, puis on divise par ln q (attention à son signe).")]
    return dict(slug="logarithme-neperien", dom="F",
                std="Fonction logarithme népérien : définition comme réciproque de exp, propriétés algébriques, équations et inéquations, dérivée, limites et croissances comparées, problèmes de seuil",
                title="Fonction logarithme népérien", short="Logarithme népérien",
                meta="Fiches de maths terminale sur le logarithme népérien : propriétés, équations, inéquations, dérivées, limites, croissances comparées et seuils. 100 exercices corrigés.",
                kb="ln(ab) = ln a + ln b", ks="y = ln x ⇔ x = e^y ; (ln u)′ = u′ ÷ u", body=body, faq=faq,
                sets=[("Propriétés algébriques", [(s1, 20)]), ("Équations", [(s2, 20)]), ("Inéquations", [(s3, 20)]),
                      ("Dérivées", [(s4, 20)]), ("Limites et seuils", [(s5, 20)])])


# ============================================================ 7. fonctions trigonométriques
def u_trigo(R):
    def ax(a, b=0):
        if b == 0:
            return E((a, "x"))
        return E((a, "x"), (b, "π")) if False else "%s %s %s" % (E((a, "x")), "+" if b > 0 else "−", pif(abs(b)))

    def s1():
        a = nz(R, -6, 6)
        b = R.choice([0, 0, Fr(1, 2), Fr(1, 3), Fr(1, 4), Fr(1, 6), Fr(-1, 3), Fr(-1, 4)])
        c = nz(R, -5, 5)
        fn = R.choice(["sin", "cos"])
        u = ax(a, b)
        cc = lambda k: d(k) if k not in (1, -1) else ("" if k == 1 else MINUS)
        if fn == "sin":
            ans = "%scos(%s)" % (cc(c * a), u)
            w = ["%scos(%s)" % (cc(c), u), "%ssin(%s)" % (cc(-c * a), u), "%scos(%s)" % (cc(-c * a), u)]
        else:
            ans = "%ssin(%s)" % (cc(-c * a), u)
            w = ["%ssin(%s)" % (cc(c * a), u), "%ssin(%s)" % (cc(-c), u), "%scos(%s)" % (cc(-c * a), u)]
        return M("Dérive f(x) = %s%s(%s)." % (cc(c), fn, u), ans, w,
                 "(sin u)′ = u′cos u et (cos u)′ = −u′sin u, avec u′ = %s : <b>%s</b>." % (d(a), ans))

    def s2():
        k = R.choice(["per", "per", "par"])
        a = R.randint(2, 8)
        fn = R.choice(["sin", "cos"])
        if k == "per":
            T = Fr(2, a)
            return M("Quelle est la plus petite période positive de f(x) = %s(%dx) ?" % (fn, a), pif(T), [pif(Fr(a, 1)) if a < 5 else pif(Fr(1, a)), pif(2 * T), pif(Fr(1, 1)) if T != 1 else pif(Fr(1, 2))],
                     "f(x + T) = %s(%dx + %dT) : il faut %dT = 2π, soit <b>T = %s</b>." % (fn, a, a, a, pif(T)))
        g = R.choice([("cos(%dx)" % a, "paire"), ("sin(%dx)" % a, "impaire"), ("x sin x", "paire"), ("x cos x", "impaire"), ("sin²(%dx)" % a, "paire"),
                      ("sin x cos x", "impaire"), ("cos(%dx) + x²" % a, "paire"), ("%d sin x" % a, "impaire")])
        return M("La fonction f(x) = %s est-elle paire, impaire ou ni l’un ni l’autre ?" % g[0], g[1], [x for x in ["paire", "impaire", "ni paire ni impaire", "paire et impaire"] if x != g[1]],
                 "cos est paire et sin est impaire ; on calcule f(−x) : f est <b>%s</b>." % g[1])

    def s3():
        t = Fr(R.randint(-11, 12), R.choice([2, 3, 4, 6]))
        fn = R.choice(["cos", "sin"])
        v = trig_val(t, fn)
        other = trig_val(t, "sin" if fn == "cos" else "cos")
        w = [other, MINUS + v if not v.startswith(MINUS) else v[1:], FR("√3", 2) if "√3" not in v else FR(1, 2), "0" if v != "0" else "1"]
        return M("Calcule %s(%s)." % (fn, pif(t)), v, w, "On place %s sur le cercle trigonométrique : <b>%s</b>." % (pif(t), v))

    def s4():
        fn = R.choice(["cos", "sin"])
        t = R.choice([Fr(1, 6), Fr(1, 4), Fr(1, 3), Fr(2, 3), Fr(3, 4), Fr(5, 6)] + ([Fr(-1, 6), Fr(-1, 4), Fr(-1, 3)] if fn == "sin" else []))
        v = trig_val(t, fn)
        I = R.choice(["]−π ; π]", "[0 ; 2π["])
        red = (lambda x: x - 2 if x > 1 else x + 2 if x <= -1 else x) if I.startswith("]") else (lambda x: x % 2)
        sol = sorted({red(t), red(-t)} if fn == "cos" else {red(t), red(1 - t)})
        bad1 = sorted({red(t), red(1 - t)} if fn == "cos" else {red(t), red(-t)})
        S_ = "{%s}" % " ; ".join(pif(x) for x in sol)
        w = ["{%s}" % pif(red(t)), "{%s}" % " ; ".join(pif(x) for x in bad1), "{%s}" % " ; ".join(pif(x) for x in sorted({red(t), red(t + 1)}))]
        return M("Résous %s x = %s sur %s." % (fn, v, I), S_, w,
                 "%s ; on garde les solutions de %s : <b>S = %s</b>." % ("cos x = cos a ⇔ x = a ou x = −a (à 2π près)" if fn == "cos" else "sin x = sin a ⇔ x = a ou x = π − a (à 2π près)", I, S_))

    def s5():
        k = R.choice(["sinax", "sinax", "cos1", "tan"])
        a, b = nz(R, -9, 9), R.randint(1, 9)
        if k == "sinax":
            return M("Quelle est la limite en 0 de sin(%s) ÷ %s ?" % (E((a, "x")), E((b, "x"))), fq(Fr(a, b)), [fq(Fr(b, a)), "0", "1", "+∞"],
                     "sin(X) ÷ X → 1 en 0 : sin(%sx) ÷ (%dx) = (%s ÷ %d) × sin(%sx) ÷ (%sx) → <b>%s</b>." % (d(a), b, d(a), b, d(a), d(a), fq(Fr(a, b))))
        if k == "cos1":
            return M("Quelle est la limite en 0 de (cos(%s) − 1) ÷ x ?" % E((a, "x")), "0", ["1", d(a), MINUS + "1"],
                     "C’est le nombre dérivé de x ↦ cos(%sx) en 0 : −%s sin 0 = <b>0</b>." % (d(a), d(a)))
        return M("Quelle est la limite en 0 de sin(%s) ÷ sin(%s) ?" % (E((a, "x")), E((b, "x"))), fq(Fr(a, b)), [fq(Fr(b, a)), "1", "0"],
                 "Numérateur ≈ %sx et dénominateur ≈ %dx près de 0 : <b>%s</b>." % (d(a), b, fq(Fr(a, b))))

    body = L(["sin et cos sont dérivables sur ℝ : sin′ = cos et cos′ = −sin. Plus généralement (sin(ax + b))′ = a cos(ax + b) et (cos(ax + b))′ = −a sin(ax + b).",
              "cos est paire, sin est impaire ; x ↦ sin(ax) et x ↦ cos(ax) sont périodiques de période 2π ÷ a.",
              "cos x = cos a ⇔ x = a + 2kπ ou x = −a + 2kπ ; sin x = sin a ⇔ x = a + 2kπ ou x = π − a + 2kπ. sin x ÷ x → 1 en 0."],
             [("f(x) = 3cos(2x + π ÷ 4)", ["u′ = 2"], "f′(x) = −6sin(2x + π ÷ 4)"),
              ("sin x = 1 ÷ 2 sur ]−π ; π]", ["sin(π ÷ 6) = 1 ÷ 2", "x = π ÷ 6 ou x = π − π ÷ 6"], "S = {π ÷ 6 ; 5π ÷ 6}")],
             [["(cos x)′ = sin x", "(cos x)′ = −sin x."],
              ["Période de cos(3x) : 6π", "2π ÷ 3."],
              ["sin x = 1 ÷ 2 ⇔ x = π ÷ 6 seulement", "Il y a aussi 5π ÷ 6 sur ]−π ; π]."]])
    faq = [("Pourquoi sin x ÷ x tend-il vers 1 en 0 ?", "C’est le nombre dérivé de sin en 0 : sin′(0) = cos 0 = 1."),
           ("Comment trouver la période de sin(ax) ?", "On cherche T tel que a(x + T) = ax + 2π : T = 2π ÷ a.")]
    return dict(slug="fonctions-trigonometriques", dom="F",
                std="Fonctions sinus et cosinus : dérivées, parité, périodicité, valeurs remarquables, équations cos x = cos a et sin x = sin a, limite de sin x ÷ x en 0",
                title="Fonctions sinus et cosinus : dérivées et équations", short="Fonctions trigonométriques",
                meta="Fiches de maths terminale sur les fonctions sinus et cosinus : dérivées, parité, période, valeurs exactes, équations et limites. 100 exercices corrigés.",
                kb="sin′ = cos et cos′ = −sin", ks="Période de sin(ax) : 2π ÷ a", body=body, faq=faq,
                sets=[("Dérivées", [(s1, 20)]), ("Parité et périodicité", [(s2, 20)]), ("Valeurs exactes", [(s3, 20)]),
                      ("Équations trigonométriques", [(s4, 20)]), ("Limites", [(s5, 20)])])


UNITS_A = [u_recurrence, u_limites_suites, u_limites_fonctions, u_continuite, u_convexite, u_logarithme, u_trigo]
