# -*- coding: utf-8 -*-
"""Own CBSE Class 12 maths makers and data (AR, TF) for the 13 NCERT chapters."""
import math
from fractions import Fraction as F
from sci_common import item

SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def _it(q, a, ws, e):
    try:
        return item(q, a, ws, e)
    except AssertionError:
        return None


def p2(k):
    return "2" + str(k).translate(SUP)


def rel(R, lv):
    k = R.choice(["rel", "fun", "inj", "refl", "sym", "onto", "bij", "elem", "elem", "ab", "rab"])
    n = R.randint(2, 9)
    m = R.randint(2, 9)
    if k == "ab":
        return _it("A has %d elements and B has %d elements. How many elements does A × B have?" % (n, m), str(n * m), [str(x) for x in dict.fromkeys([n + m, 2 ** (n * m), n ** m, n * m + 1]) if x != n * m][:3],
                   "n(A × B) = n(A) × n(B) = %d × %d = %d." % (n, m, n * m))
    if k == "rab":
        return _it("How many relations are there from a set A with %d elements to a set B with %d elements?" % (n, m), p2(n * m), [p2(n + m), str(n * m), "%d%s" % (m, str(n).translate(SUP))],
                   "A relation from A to B is a subset of A × B, which has %d elements: 2^%d relations." % (n * m, n * m))
    if k == "rel":
        return _it("How many relations are there on a set A with %d elements?" % n, p2(n * n), [p2(n), p2(2 * n), str(n * n)], "A relation is any subset of A × A, which has %d² = %d elements, so there are 2^%d relations." % (n, n * n, n * n))
    if k == "fun":
        return _it("How many functions are there from a set with %d elements to a set with %d elements?" % (n, m), "%d%s" % (m, str(n).translate(SUP)),
                   ["%d%s" % (n, str(m).translate(SUP)), str(n * m), p2(n * m)], "Each of the %d elements has %d choices: %d^%d." % (n, m, m, n))
    if k == "inj":
        if n > m:
            n, m = m, n
        v = math.perm(m, n)
        return _it("How many one-one functions are there from a set with %d elements to a set with %d elements?" % (n, m), str(v),
                   [str(x) for x in dict.fromkeys([m ** n, math.comb(m, n), n * m, math.factorial(m)]) if x != v][:3], "The number of one-one functions is ᵐPₙ = %d!/(%d − %d)! = %d." % (m, m, n, v))
    if k == "refl":
        return _it("How many reflexive relations are there on a set with %d elements?" % n, p2(n * n - n), [p2(n * n), p2(n), p2(n * (n + 1) // 2)],
                   "The %d pairs (a, a) must be included; the other %d pairs are free: 2^%d." % (n, n * n - n, n * n - n))
    if k == "sym":
        return _it("How many symmetric relations are there on a set with %d elements?" % n, p2(n * (n + 1) // 2), [p2(n * n), p2(n * n - n), p2(n)],
                   "Choose freely the %d pairs (a, a) and the %d unordered pairs {a, b}: 2^%d." % (n, n * (n - 1) // 2, n * (n + 1) // 2))
    if k == "bij":
        return _it("How many bijections are there from a set with %d elements to itself?" % n, str(math.factorial(n)), [str(x) for x in dict.fromkeys([n ** n, 2 ** n, n * n, math.factorial(n - 1)]) if x != math.factorial(n)][:3],
                   "A bijection is a permutation of the %d elements: %d! = %d." % (n, n, math.factorial(n)))
    if k == "onto":
        if n < m:
            return _it("How many onto functions are there from a set with %d elements to a set with %d elements?" % (n, m), "0", ["1", str(m ** n), str(math.perm(m, n))],
                       "A function from a smaller set cannot cover all %d elements, so there are none." % m)
        if m != 2:
            m = 2
        v = 2 ** n - 2
        return _it("How many onto functions are there from a set with %d elements to a set with 2 elements?" % n, str(v), [str(2 ** n), str(n * 2), str(2 ** n - 1)],
                   "All 2^%d functions except the two constant ones: %d − 2 = %d." % (n, 2 ** n, v))
    a = R.randint(1, 12)
    mod = R.randint(2, 6)
    S = list(range(R.choice([0, 1]), R.randint(8, 20) + 1))
    cls = [x for x in S if (x - a) % mod == 0]
    good = "{" + ", ".join(map(str, cls)) + "}"
    w1 = "{" + ", ".join(str(x) for x in S if x % mod == 0) + "}"
    w2 = "{" + ", ".join(str(x) for x in S if (x - a) % (mod + 1) == 0) + "}"
    w3 = "{" + ", ".join(str(x) for x in cls if x != a) + "}"
    if a not in S:
        return None
    return _it("On A = {1, 2, …, %d}, R = {(x, y) : x − y is divisible by %d}. What is the equivalence class [%d]?" % (S[-1], mod, a), good, [w1, w2, w3],
               "[%d] contains every x in A with x − %d divisible by %d: %s." % (a, a, mod, good))


def area(R, lv):
    k = R.choice(["line", "para", "circle", "between", "ellipse", "sqrt", "cube", "horiz", "lines2", "tri", "tri"])
    fm = lambda x: str(x) + " sq units"
    if k == "tri":
        pts = [(R.randint(-3, 6), R.randint(-3, 6)) for _ in range(3)]
        (x1, y1), (x2, y2), (x3, y3) = pts
        d2 = abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
        if d2 == 0:
            return None
        v = F(d2, 2)
        return _it("Using integration (or the determinant), find the area of the triangle with vertices (%d, %d), (%d, %d) and (%d, %d)." % (x1, y1, x2, y2, x3, y3),
                   fm(v), [fm(x) for x in dict.fromkeys([d2, F(d2, 4), v + 1, v + F(1, 2)]) if x != v][:3],
                   "Area = ½|x₁(y₂ − y₃) + x₂(y₃ − y₁) + x₃(y₁ − y₂)| = ½ × %d = %s sq units." % (d2, v))
    if k == "sqrt":
        a = R.randint(1, 8)
        v = F(2 * a ** 3, 3)
        return _it("Find the area under y = √x from x = 0 to x = %d." % (a * a), fm(v), [fm(F(a ** 3, 2)), fm(F(a * a, 2)), fm(F(a ** 3, 3))],
                   "∫₀^%d √x dx = (2/3)x^(3/2) = (2/3) × %d³ = %s sq units." % (a * a, a, v))
    if k == "cube":
        a = R.randint(1, 5)
        v = F(a ** 4, 4)
        return _it("Find the area under y = x³ from x = 0 to x = %d." % a, fm(v), [fm(F(a ** 4, 3)), fm(F(a ** 3, 3)), fm(a ** 3)], "∫₀^%d x³ dx = %d⁴/4 = %s sq units." % (a, a, v))
    if k == "horiz":
        a = R.randint(1, 6)
        v = F(4 * a ** 3, 3)
        return _it("Find the area enclosed by the parabola y = x² and the line y = %d." % (a * a), fm(v), [fm(F(2 * a ** 3, 3)), fm(2 * a ** 3), fm(F(a ** 3, 3))],
                   "They meet at x = ±%d; area = ∫₋%d^%d (%d − x²) dx = 4 × %d³/3 = %s sq units." % (a, a, a, a * a, a, v))
    if k == "lines2":
        m = R.randint(2, 9)
        a = R.randint(1, 9)
        v = F((m - 1) * a * a, 2)
        return _it("Find the area between the lines y = %dx and y = x from x = 0 to x = %d." % (m, a), fm(v), [fm(F(m * a * a, 2)), fm((m - 1) * a), fm((m - 1) * a * a)],
                   "∫₀^%d (%dx − x) dx = %d × %d²/2 = %s sq units." % (a, m, m - 1, a, v))
    if k == "line":
        m = R.randint(1, 9)
        a = R.randint(1, 12)
        v = F(m * a * a, 2)
        fm = lambda x: str(x) + " sq units"
        return _it("Find the area bounded by y = %sx, the x-axis and the line x = %d." % ("" if m == 1 else m, a), fm(v), [fm(m * a * a), fm(F(m * a, 2)), fm(F(m * a * a, 3))],
                   "∫₀^%d %sx dx = %d × %d²/2 = %s sq units." % (a, "" if m == 1 else m, m, a, v))
    if k == "para":
        a = R.randint(1, 6)
        v = F(a ** 3, 3)
        fm = lambda x: str(x) + " sq units"
        return _it("Find the area under y = x² from x = 0 to x = %d." % a, fm(v), [fm(F(a ** 3, 2)), fm(a ** 2), fm(F(a ** 2, 3))],
                   "∫₀^%d x² dx = %d³/3 = %s sq units." % (a, a, v))
    if k == "circle":
        r = R.randint(1, 9)
        return _it("Find the area enclosed by the circle x² + y² = %d." % (r * r), "%sπ sq units" % ("" if r == 1 else r * r),
                   ["%sπ sq units" % (2 * r), "%dπ/4 sq units" % (r * r), "%sπ sq units" % (r if r > 1 else 2)], "Area = 4∫₀^%d √(%d − x²) dx = π%d² = %dπ sq units." % (r, r * r, r, r * r))
    if k == "ellipse":
        a, b = R.sample(range(2, 10), 2)
        return _it("Find the area of the ellipse x²/%d + y²/%d = 1." % (a * a, b * b), "%dπ sq units" % (a * b), ["%dπ sq units" % (a * a * b * b), "%dπ sq units" % (a + b), "%dπ sq units" % (2 * a * b)],
                   "Area of an ellipse = πab = π × %d × %d = %dπ sq units." % (a, b, a * b))
    kk = R.randint(1, 6)
    v = F(kk ** 3, 6)
    fm = lambda x: str(x) + " sq units"
    return _it("Find the area enclosed between the parabola y = x² and the line y = %sx." % ("" if kk == 1 else kk), fm(v), [fm(F(kk ** 3, 3)), fm(F(kk ** 3, 2)), fm(F(kk ** 2, 6))],
               "They meet at x = 0 and x = %d; area = ∫₀^%d (%sx − x²) dx = %d³/6 = %s sq units." % (kk, kk, "" if kk == 1 else kk, kk, v))


def AR(a, b, c, d):
    return (a, b, c, d)


DATA_M = {
    "relations-and-functions": {"OWN": [(8, rel)], "AR": [
        AR("The relation R = {(a, b) : a ≤ b} on ℝ is not symmetric.", "The relation a ≤ b on ℝ is symmetric.", "2 ≤ 3 but 3 ≤ 2 is false.", "a ≤ b always implies b ≤ a."),
        AR("f(x) = x² from ℝ to ℝ is not one-one.", "f(x) = x² from ℝ to ℝ is one-one.", "f(−1) = f(1) = 1.", "Different inputs always give different squares."),
        AR("f(x) = 2x + 3 from ℝ to ℝ is a bijection.", "f(x) = 2x + 3 from ℝ to ℝ is not onto.", "It is one-one and every real y has the preimage (y − 3)/2.", "It is a constant function."),
        AR("An equivalence relation divides a set into disjoint classes.", "Equivalence classes always overlap.", "Two equivalence classes are either equal or disjoint.", "Every class contains all elements."),
        AR("The identity relation on a set is reflexive.", "The identity relation on a set is not reflexive.", "It contains every pair (a, a).", "It contains no pair (a, a).")],
        "TF": [("A relation that is reflexive, symmetric and transitive is an equivalence relation.", "A relation that is only reflexive is an equivalence relation."),
               ("A function is invertible if and only if it is a bijection.", "Every function is invertible."),
               ("The empty relation is transitive.", "The empty relation is reflexive on a non-empty set."),
               ("A one-one function from a finite set to itself is onto.", "A one-one function from a finite set to itself is never onto."),
               ("f(x) = |x| from ℝ to ℝ is neither one-one nor onto.", "f(x) = |x| from ℝ to ℝ is a bijection."),
               ("The universal relation A × A is an equivalence relation.", "The universal relation is never symmetric.")], "SHARE": 0.3},
    "inverse-trigonometric-functions": {"AR": [
        AR("The principal value of sin⁻¹(1/2) is π/6.", "The principal value of sin⁻¹(1/2) is 5π/6.", "The principal value branch of sin⁻¹ is [−π/2, π/2].", "The principal branch of sin⁻¹ is [0, π]."),
        AR("cos⁻¹(−x) = π − cos⁻¹ x.", "cos⁻¹(−x) = −cos⁻¹ x.", "The range of cos⁻¹ is [0, π].", "The range of cos⁻¹ is [−π/2, π/2]."),
        AR("tan⁻¹ x + cot⁻¹ x = π/2.", "tan⁻¹ x + cot⁻¹ x = π.", "The two angles are complementary.", "The two angles are supplementary."),
        AR("sin⁻¹ 2 is not defined.", "sin⁻¹ 2 = π/2 + 1.", "The domain of sin⁻¹ is [−1, 1].", "The domain of sin⁻¹ is all real numbers."),
        AR("The principal value of tan⁻¹(−1) is −π/4.", "The principal value of tan⁻¹(−1) is 3π/4.", "The range of tan⁻¹ is (−π/2, π/2).", "The range of tan⁻¹ is [0, π].")],
        "TF": [("sin⁻¹ x + cos⁻¹ x = π/2.", "sin⁻¹ x + cos⁻¹ x = π."),
               ("The domain of tan⁻¹ is ℝ.", "The domain of tan⁻¹ is [−1, 1]."),
               ("sin⁻¹(−x) = −sin⁻¹ x.", "sin⁻¹(−x) = π − sin⁻¹ x."),
               ("The range of sec⁻¹ excludes π/2.", "The range of sec⁻¹ includes π/2."),
               ("cos(cos⁻¹ x) = x for −1 ≤ x ≤ 1.", "cos(cos⁻¹ x) = x for every real x."),
               ("sin⁻¹ x does not mean 1/sin x.", "sin⁻¹ x always means 1/sin x.")]},
    "matrices": {"AR": [
        AR("AB is defined when the number of columns of A equals the number of rows of B.", "AB is defined only when A and B have the same order.", "Each entry of AB is a row of A times a column of B.", "Matrices are multiplied entry by entry."),
        AR("Matrix multiplication is not commutative in general.", "Matrix multiplication is always commutative.", "AB and BA may differ even when both are defined.", "AB = BA for all square matrices."),
        AR("(AB)′ = B′A′.", "(AB)′ = A′B′.", "Transposing reverses the order of a product.", "Transposing keeps the order of a product."),
        AR("Every square matrix is the sum of a symmetric and a skew-symmetric matrix.", "Only symmetric matrices can be written as such a sum.", "A = ½(A + A′) + ½(A − A′).", "A = (A + A′)(A − A′)."),
        AR("The diagonal entries of a skew-symmetric matrix are zero.", "The diagonal entries of a skew-symmetric matrix are 1.", "aᵢᵢ = −aᵢᵢ gives aᵢᵢ = 0.", "aᵢᵢ = aᵢᵢ gives aᵢᵢ = 1.")],
        "TF": [("A matrix of order m × n has mn entries.", "A matrix of order m × n has m + n entries."),
               ("A symmetric matrix satisfies A′ = A.", "A symmetric matrix satisfies A′ = −A."),
               ("The identity matrix I satisfies AI = IA = A.", "The identity matrix satisfies AI = 0."),
               ("A zero matrix has all entries 0.", "A zero matrix has all diagonal entries 1."),
               ("(A + B)′ = A′ + B′.", "(A + B)′ = A′B′."),
               ("A diagonal matrix has zero entries off the main diagonal.", "A diagonal matrix has zero entries on the main diagonal.")]},
    "determinants": {"AR": [
        AR("A square matrix with |A| = 0 has no inverse.", "Every square matrix has an inverse.", "A⁻¹ = adj A/|A| needs |A| ≠ 0.", "A⁻¹ = |A| × adj A."),
        AR("Interchanging two rows changes the sign of a determinant.", "Interchanging two rows does not change a determinant.", "Each such swap multiplies the determinant by −1.", "Rows can be swapped freely without effect."),
        AR("If two rows are identical, the determinant is zero.", "If two rows are identical, the determinant is 1.", "Swapping them gives Δ = −Δ.", "Identical rows double the determinant."),
        AR("|kA| = kⁿ|A| for an n × n matrix.", "|kA| = k|A| for an n × n matrix.", "Each of the n rows is multiplied by k.", "Only one row is multiplied by k."),
        AR("Three points are collinear when the area determinant is zero.", "Three points are collinear when the area determinant is 1.", "The triangle they form has zero area.", "The triangle they form has unit area.")],
        "TF": [("|AB| = |A||B|.", "|AB| = |A| + |B|."),
               ("|A′| = |A|.", "|A′| = −|A|."),
               ("A(adj A) = |A| I.", "A(adj A) = I always."),
               ("A system AX = B has a unique solution when |A| ≠ 0.", "A system AX = B has no solution when |A| ≠ 0."),
               ("|A⁻¹| = 1/|A|.", "|A⁻¹| = |A|."),
               ("The determinant of a 2 × 2 matrix [a b; c d] is ad − bc.", "The determinant of [a b; c d] is ab − cd.")]},
    "continuity-and-differentiability": {"AR": [
        AR("f(x) = |x| is continuous at x = 0.", "f(x) = |x| is discontinuous at x = 0.", "The left limit, right limit and value at 0 are all 0.", "The limits at 0 are different."),
        AR("f(x) = |x| is not differentiable at x = 0.", "f(x) = |x| is differentiable at x = 0.", "Its left derivative is −1 and right derivative is 1.", "Both one-sided derivatives are 0."),
        AR("Every differentiable function is continuous.", "Every continuous function is differentiable.", "Differentiability needs the limit of the difference quotient, which forces continuity.", "Continuity forces a smooth graph."),
        AR("d/dx(eˣ) = eˣ.", "d/dx(eˣ) = x eˣ⁻¹.", "eˣ is its own derivative.", "The power rule applies to eˣ."),
        AR("d/dx(log x) = 1/x for x > 0.", "d/dx(log x) = log x.", "log x is the inverse of eˣ.", "log x is a polynomial.")],
        "TF": [("The chain rule: d/dx f(g(x)) = f′(g(x)) g′(x).", "The chain rule: d/dx f(g(x)) = f′(x) g′(x)."),
               ("Polynomial functions are continuous everywhere.", "Polynomial functions are discontinuous at x = 0."),
               ("d/dx(sin x) = cos x.", "d/dx(sin x) = −cos x."),
               ("d/dx(sin⁻¹ x) = 1/√(1 − x²).", "d/dx(sin⁻¹ x) = −1/√(1 − x²)."),
               ("Logarithmic differentiation helps with xˣ.", "xˣ can be differentiated by the power rule."),
               ("The greatest integer function is discontinuous at integers.", "The greatest integer function is continuous everywhere.")]},
    "application-of-derivatives": {"KB": "Sign of f′ shows where f increases or decreases", "AR": [
        AR("f(x) = eˣ is increasing on ℝ.", "f(x) = eˣ is decreasing on ℝ.", "f′(x) = eˣ > 0 for all x.", "f′(x) = −eˣ."),
        AR("f has a local maximum at c if f′(c) = 0 and f″(c) < 0.", "f has a local maximum at c if f″(c) > 0.", "The graph is concave down at c.", "The graph is concave up at c."),
        AR("The slope of the tangent to y = x² at x = 3 is 6.", "The slope of the tangent to y = x² at x = 3 is 9.", "dy/dx = 2x.", "dy/dx = x²."),
        AR("A continuous function on [a, b] attains a maximum and a minimum.", "A continuous function on [a, b] may have no maximum.", "A closed interval and continuity guarantee extreme values.", "Continuous functions are always constant."),
        AR("The rate of change of the area of a circle is 2πr dr/dt.", "The rate of change of the area of a circle is πr² dr/dt.", "A = πr² and dA/dt = 2πr dr/dt.", "A = 2πr.")],
        "TF": [("Critical points are where f′(x) = 0 or f′ does not exist.", "Critical points are where f(x) = 0 only."),
               ("The normal is perpendicular to the tangent.", "The normal is parallel to the tangent."),
               ("If f′(x) < 0 on an interval, f is decreasing there.", "If f′(x) < 0, f is increasing."),
               ("A local maximum need not be the absolute maximum.", "A local maximum is always the absolute maximum."),
               ("The second derivative test fails when f″(c) = 0.", "The second derivative test always works."),
               ("Slope of the normal = −1/(slope of the tangent).", "Slope of the normal = slope of the tangent.")]},
    "integrals": {"AR": [
        AR("∫ 1/x dx = log|x| + C.", "∫ 1/x dx = x⁰/0 + C.", "d/dx(log|x|) = 1/x.", "The power rule works for n = −1."),
        AR("∫ₐᵃ f(x) dx = 0 for an odd function f.", "∫₋ₐᵃ f(x) dx = 2∫₀ᵃ f(x) dx for an odd function.", "The areas on the two sides cancel.", "The areas on the two sides add."),
        AR("∫ eˣ dx = eˣ + C.", "∫ eˣ dx = eˣ⁺¹/(x + 1) + C.", "eˣ is its own derivative.", "The power rule applies to eˣ."),
        AR("∫₀^(π/2) sin x dx = 1.", "∫₀^(π/2) sin x dx = 0.", "−cos(π/2) + cos 0 = 1.", "sin(π/2) − sin 0 = 0."),
        AR("Integration by parts uses ∫u dv = uv − ∫v du.", "Integration by parts uses ∫u dv = ∫u ∫v.", "It comes from the product rule.", "It comes from the chain rule.")],
        "TF": [("∫ xⁿ dx = xⁿ⁺¹/(n + 1) + C for n ≠ −1.", "∫ xⁿ dx = nxⁿ⁻¹ + C."),
               ("∫ cos x dx = sin x + C.", "∫ cos x dx = −sin x + C."),
               ("∫ₐᵇ f(x) dx = −∫ᵇₐ f(x) dx.", "∫ₐᵇ f(x) dx = ∫ᵇₐ f(x) dx."),
               ("∫ dx/(1 + x²) = tan⁻¹ x + C.", "∫ dx/(1 + x²) = sin⁻¹ x + C."),
               ("∫ₐᵇ f(x) dx = ∫ₐᵇ f(a + b − x) dx.", "∫ₐᵇ f(x) dx = ∫ₐᵇ f(x − a − b) dx."),
               ("An indefinite integral includes a constant C.", "An indefinite integral never needs a constant.")]},
    "application-of-integrals": {"OWN": [(8, area)], "AR": [
        AR("The area of a region is never negative.", "The area of a region can be negative.", "We take |∫ f(x) dx| for parts below the axis.", "Area equals the integral even when it is negative."),
        AR("The area of the circle x² + y² = a² is πa².", "The area of the circle x² + y² = a² is 2πa.", "It is 4∫₀ᵃ √(a² − x²) dx.", "It is 2∫₀ᵃ x dx."),
        AR("The area between y = x² and y = x is 1/6.", "The area between y = x² and y = x is 1/2.", "∫₀¹ (x − x²) dx = 1/2 − 1/3.", "∫₀¹ x² dx = 1/2."),
        AR("Area between two curves = ∫(upper − lower) dx.", "Area between two curves = ∫(lower − upper) dx.", "The upper curve has larger y-values.", "The lower curve has larger y-values."),
        AR("The area of the ellipse x²/a² + y²/b² = 1 is πab.", "The area of the ellipse is π(a + b).", "It is 4∫₀ᵃ (b/a)√(a² − x²) dx.", "It is 2∫₀ᵃ x dx.")],
        "TF": [("Area under y = f(x) from a to b is ∫ₐᵇ f(x) dx when f ≥ 0.", "Area under y = f(x) is f(b) − f(a)."),
               ("Area bounded by x = g(y) uses ∫ g(y) dy.", "Area bounded by x = g(y) always uses ∫ g(y) dx."),
               ("By symmetry, the area of a circle is 4 times one quadrant.", "The area of a circle is 2 times one quadrant."),
               ("Intersection points give the limits of integration.", "The limits are always 0 and 1."),
               ("∫₀² x dx = 2.", "∫₀² x dx = 4."),
               ("A region symmetric about the y-axis has twice the area of one half.", "A symmetric region has half the area of one half.")], "SHARE": 0.3},
    "differential-equations": {"OWN": [(2.5, f) for _, f in __import__("in_exam_math").M["de"]], "KB": "Order = highest derivative; degree = its power", "AR": [
        AR("dy/dx = y has the solution y = Ceˣ.", "dy/dx = y has the solution y = x + C.", "Separating gives log|y| = x + c.", "Integrating gives y = x²/2."),
        AR("The order of d²y/dx² + y = 0 is 2.", "The order of d²y/dx² + y = 0 is 1.", "The highest derivative is the second derivative.", "The highest power of y is 1."),
        AR("The degree of (y″)³ + y′ = 0 is 3.", "The degree of (y″)³ + y′ = 0 is 2.", "The highest derivative y″ is raised to the power 3.", "The degree is the order."),
        AR("The integrating factor of dy/dx + Py = Q is e^(∫P dx).", "The integrating factor of dy/dx + Py = Q is ∫P dx.", "Multiplying by it makes the left side d/dx(y × IF).", "It makes Q equal to zero."),
        AR("The general solution of an nth order equation has n arbitrary constants.", "The general solution has one constant for any order.", "Each integration introduces a constant.", "Constants are never needed.")],
        "TF": [("A particular solution has no arbitrary constants.", "A particular solution has two arbitrary constants."),
               ("y′ + y = 0 is linear.", "y′ + y² = 0 is linear."),
               ("Variables separable form: dy/dx = f(x)g(y).", "Variables separable form: dy/dx = f(x) + g(y)."),
               ("A homogeneous equation can be solved with y = vx.", "A homogeneous equation is solved with y = x + v."),
               ("The degree is defined only when the equation is a polynomial in derivatives.", "Every differential equation has a degree."),
               ("dy/dx = 2x gives y = x² + C.", "dy/dx = 2x gives y = 2 + C.")]},
    "vector-algebra": {"AR": [
        AR("a · b = 0 for perpendicular non-zero vectors.", "a · b = 0 for parallel vectors.", "a · b = |a||b| cos θ and cos 90° = 0.", "a · b = |a||b| sin θ."),
        AR("a × b = 0 for parallel vectors.", "a × b = 0 for perpendicular vectors.", "|a × b| = |a||b| sin θ and sin 0° = 0.", "|a × b| = |a||b| cos θ."),
        AR("a × b = −(b × a).", "a × b = b × a.", "The cross product is anti-commutative.", "The cross product is commutative."),
        AR("î · î = 1.", "î · î = 0.", "î is a unit vector at 0° to itself.", "î is perpendicular to itself."),
        AR("The area of a parallelogram with sides a and b is |a × b|.", "The area of a parallelogram is a · b.", "|a × b| = |a||b| sin θ = base × height.", "a · b = base × height.")],
        "TF": [("î × ĵ = k̂.", "î × ĵ = −k̂."),
               ("A unit vector has magnitude 1.", "A unit vector has magnitude 0."),
               ("The projection of a on b is (a · b)/|b|.", "The projection of a on b is a × b."),
               ("Collinear vectors are parallel to the same line.", "Collinear vectors are always perpendicular."),
               ("|a + b| ≤ |a| + |b|.", "|a + b| ≥ |a| + |b| always."),
               ("The dot product is a scalar.", "The dot product is a vector.")]},
    "three-dimensional-geometry": {"AR": [
        AR("The direction cosines of a line satisfy l² + m² + n² = 1.", "Direction cosines satisfy l + m + n = 1.", "They are the components of a unit vector along the line.", "They are any three numbers."),
        AR("Skew lines do not intersect.", "Skew lines always intersect.", "They are neither parallel nor intersecting.", "They lie in the same plane."),
        AR("The angle between two lines uses their direction ratios.", "The angle between two lines uses their intercepts.", "cos θ = |a₁a₂ + b₁b₂ + c₁c₂|/(|a||b|).", "cos θ = sum of intercepts."),
        AR("Lines with direction ratios proportional are parallel.", "Lines with proportional direction ratios are perpendicular.", "They have the same direction.", "Their dot product is zero."),
        AR("The shortest distance between parallel lines can be found with a cross product.", "The shortest distance between parallel lines is always zero.", "d = |b × (a₂ − a₁)|/|b|.", "d = a₁ · a₂.")],
        "TF": [("The vector equation of a line is r = a + λb.", "The vector equation of a line is r = λa × b."),
               ("Perpendicular lines satisfy a₁a₂ + b₁b₂ + c₁c₂ = 0.", "Perpendicular lines satisfy a₁a₂ + b₁b₂ + c₁c₂ = 1."),
               ("The direction cosines of the x-axis are 1, 0, 0.", "The direction cosines of the x-axis are 0, 1, 0."),
               ("Direction ratios are proportional to direction cosines.", "Direction ratios must add up to 1."),
               ("The distance between (x₁, y₁, z₁) and (x₂, y₂, z₂) uses √(Δx² + Δy² + Δz²).", "The distance is Δx + Δy + Δz."),
               ("Two lines in space may be skew.", "Two lines in space always meet or are parallel.")]},
    "linear-programming": {"AR": [
        AR("The optimal value of a linear objective occurs at a corner point.", "The optimal value always occurs at the centre of the region.", "A linear function attains its extreme values on a bounded region at vertices.", "Linear functions are constant on regions."),
        AR("An unbounded region may have no maximum.", "Every unbounded region has a maximum.", "Z can grow without limit in that direction.", "Z is always bounded."),
        AR("Non-negativity constraints are x ≥ 0, y ≥ 0.", "Non-negativity constraints are x ≤ 0, y ≤ 0.", "Quantities such as items made cannot be negative.", "Quantities must be negative."),
        AR("The feasible region is the common region of all constraints.", "The feasible region satisfies only one constraint.", "A feasible point must satisfy every constraint.", "A feasible point may break the constraints."),
        AR("If two corner points give the same maximum, every point on the edge joining them does too.", "Only one point can give the maximum.", "Z is linear along the edge.", "Z is quadratic along the edge.")],
        "TF": [("The objective function is linear.", "The objective function is quadratic."),
               ("Constraints are linear inequalities.", "Constraints are quadratic equations."),
               ("The corner point method checks Z at every vertex.", "The corner point method checks Z only at the origin."),
               ("A bounded feasible region always has a maximum and a minimum of Z.", "A bounded region never has a maximum."),
               ("The feasible region of x + y ≤ 4, x, y ≥ 0 is a triangle.", "The feasible region of x + y ≤ 4, x, y ≥ 0 is a circle."),
               ("Infeasible problems have no feasible region.", "Infeasible problems have an infinite feasible region.")]},
    "probability": {"AR": [
        AR("P(A | B) = P(A ∩ B)/P(B).", "P(A | B) = P(A) × P(B) always.", "Conditional probability restricts the sample space to B.", "Conditional probability ignores B."),
        AR("For independent events P(A ∩ B) = P(A)P(B).", "For independent events P(A ∩ B) = 0.", "The occurrence of one does not change the probability of the other.", "Independent events cannot happen together."),
        AR("Mutually exclusive events with non-zero probabilities are not independent.", "Mutually exclusive events are always independent.", "P(A ∩ B) = 0 ≠ P(A)P(B).", "P(A ∩ B) = P(A)P(B) for them."),
        AR("Bayes’ theorem finds P(Eᵢ | A).", "Bayes’ theorem finds only P(A).", "It reverses conditional probability using the total probability.", "It adds probabilities of all events."),
        AR("The probabilities of a random variable add up to 1.", "The probabilities of a random variable add up to 0.", "Some value must occur.", "No value can occur.")],
        "TF": [("Mean of a random variable E(X) = Σ xᵢpᵢ.", "Mean of a random variable E(X) = Σ pᵢ."),
               ("Var(X) = E(X²) − [E(X)]².", "Var(X) = E(X) − E(X²)."),
               ("P(A′) = 1 − P(A).", "P(A′) = P(A) − 1."),
               ("Total probability: P(A) = Σ P(Eᵢ)P(A | Eᵢ).", "Total probability: P(A) = Σ P(Eᵢ)."),
               ("0 ≤ P(A) ≤ 1.", "P(A) can be greater than 1."),
               ("P(A | A) = 1 when P(A) > 0.", "P(A | A) = 0.")]},
}
