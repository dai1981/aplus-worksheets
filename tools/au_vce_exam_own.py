# -*- coding: utf-8 -*-
"""Own makers for the VCE practice (au/vce): f(R, lv) -> {q, c, a, e}. Registered in uk_gcse_own.MAKERS by au_vce_exam.
  recursion   first-order linear recurrences, depreciation and reducing-balance loans by recursion (General Mathematics)
  timeseries  moving averages, seasonal indices, deseasonalising, trends (General Mathematics)
  matrices    order, elements, products, determinants, inverses, transition matrices (General Mathematics)
  regression  residuals, slope and intercept, r and r², interpolation (General Mathematics)
  proportion  sample proportions, standard error, approximate 95% confidence intervals (Mathematical Methods)
The v-names (vfinance, vnetworks, vtrigid) are the HSC makers under another name, so they give other questions.
"""
import math
from fractions import Fraction

from au_hsc_exam_own import NAMES, it, money, pct, FINANCE, NETWORKS, TRIGID, fr

NB = "\u00a0"


def num(x, d=2):
    s = ("%." + str(d) + "f") % x
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    if s == "-0":
        s = "0"
    return s.replace("-", "−")


def sub(n):
    return "<sub>" + n + "</sub>"


# ---------------------------------------------------------------- recursion
def rec_terms(R, lv):
    a = R.choice([0.5, 0.8, 1.2, 1.5, 2, 3, -1, -2]) if lv > 0.4 else R.choice([1, 2, 3])
    d = R.choice([-6, -5, -4, -3, -2, 2, 3, 4, 5, 8, 10])
    u0 = R.choice([2, 4, 5, 10, 20, 40, 50, 100])
    k = R.choice([2, 3]) if lv > 0.3 else 2
    u = [u0]
    for _ in range(k):
        u.append(a * u[-1] + d)
    if any(abs(x) > 10 ** 5 or abs(x - round(x, 2)) > 1e-9 for x in u):
        return None
    an = num(a)
    rule = "u" + sub("n+1") + " = " + ("" if a == 1 else an + "u" + sub("n") if a != -1 else "−u" + sub("n"))
    if a == 1:
        rule += "u" + sub("n")
    rule += (" + %s" % num(d) if d > 0 else " − %s" % num(-d))
    q = "A sequence is defined by %s, u%s = %s. What is u%s?" % (rule, sub("0"), num(u0), sub(str(k)))
    ans = num(u[-1])
    ws = [num(u[-2]), num(a * u[-2] - d), num(a * (u[-2] + d)), num(u[-1] + d), num(u0 + k * d)]
    e = "Apply the rule %d times: %s." % (k, ", ".join("u%s = %s" % (sub(str(i)), num(x)) for i, x in enumerate(u)))
    return it(q, ans, ws, e, R)


def rec_model(R, lv):
    kind = R.choice(["simple", "compound", "flat", "reducing", "loan", "annuity"])
    V = R.choice(range(2000, 60001, 500))
    if kind == "simple":
        r = R.choice([3, 4, 5, 6, 8])
        D = V * r / 100
        q = "An investment of %s earns %s p.a. simple interest. Which recurrence relation models its value V%s after n years?" % (money(V), pct(r), sub("n"))
        a = "V%s = %s, V%s = V%s + %s" % (sub("0"), money(V), sub("n+1"), sub("n"), money(D))
        ws = ["V%s = %s, V%s = %s V%s" % (sub("0"), money(V), sub("n+1"), num(1 + r / 100), sub("n")),
              "V%s = %s, V%s = V%s − %s" % (sub("0"), money(V), sub("n+1"), sub("n"), money(D)),
              "V%s = %s, V%s = V%s + %s" % (sub("0"), money(V), sub("n+1"), sub("n"), str(r))]
        e = "Simple interest adds the same amount each year: %s%% of %s = %s." % (num(r), money(V), money(D))
    elif kind == "compound":
        r = R.choice([3, 4, 4.5, 5, 6, 7.2])
        q = "An investment of %s earns %s p.a. compounding annually. Which recurrence relation models its value?" % (money(V), pct(r))
        a = "V%s = %s, V%s = %s V%s" % (sub("0"), money(V), sub("n+1"), num(1 + r / 100, 4), sub("n"))
        ws = ["V%s = %s, V%s = V%s + %s" % (sub("0"), money(V), sub("n+1"), sub("n"), money(V * r / 100)),
              "V%s = %s, V%s = %s V%s" % (sub("0"), money(V), sub("n+1"), num(r / 100, 4), sub("n")),
              "V%s = %s, V%s = %s V%s" % (sub("0"), money(V), sub("n+1"), num(1 - r / 100, 4), sub("n"))]
        e = "Compound growth multiplies by 1 + r ÷ 100 = %s each year." % num(1 + r / 100, 4)
    elif kind == "flat":
        D = R.choice(range(500, 4001, 250))
        n = R.choice([2, 3, 4, 5])
        if V - n * D <= 0:
            return None
        q = "A machine bought for %s depreciates by %s each year (flat rate). What is its value after %d years?" % (money(V), money(D), n)
        a = money(V - n * D)
        ws = [money(V - (n - 1) * D), money(V - (n + 1) * D), money(V * (1 - D / V) ** n), money(V + n * D)]
        e = "V%s = V%s − %s, so after %d years the value is %s − %d × %s = %s." % (sub("n+1"), sub("n"), money(D), n, money(V), n, money(D), a)
    elif kind == "reducing":
        r = R.choice([10, 12, 15, 20, 25])
        n = R.choice([2, 3, 4])
        val = V * (1 - r / 100) ** n
        q = "A car bought for %s depreciates at %s per year (reducing balance). What is its value after %d years, to the nearest dollar?" % (money(V), pct(r), n)
        a = money(round(val), False)
        ws = [money(round(V * (1 - n * r / 100)), False), money(round(V * (1 - r / 100) ** (n - 1)), False), money(round(V * (1 + r / 100) ** n), False),
              money(round(V * (r / 100) ** n), False)]
        e = "V%s = %s V%s, so V%s = %s × %s%s = %s." % (sub("n+1"), num(1 - r / 100), sub("n"), sub(str(n)), money(V), num(1 - r / 100), "<sup>%d</sup>" % n, a)
    elif kind == "loan":
        P = R.choice(range(10000, 300001, 5000))
        r = R.choice([4.8, 6, 7.2, 9, 12])
        pay = R.choice(range(int(P * r / 1200) + 100, int(P * r / 1200) + 3000, 50))
        b1 = P * (1 + r / 1200) - pay
        b2 = b1 * (1 + r / 1200) - pay
        q = "A loan of %s is charged %s p.a. interest, compounding monthly, and is repaid at %s per month. What is the balance after 2 payments, to the nearest cent?" % (money(P), pct(r), money(pay))
        a = money(b2)
        ws = [money(b1), money(P - 2 * pay), money(P * (1 + r / 100) - 2 * pay), money(b2 + pay)]
        e = "B%s = %s B%s − %s. B%s = %s, B%s = %s." % (sub("n+1"), num(1 + r / 1200, 4), sub("n"), money(pay), sub("1"), money(b1), sub("2"), a)
    else:
        P = R.choice(range(100000, 600001, 10000))
        r = R.choice([3.6, 4.8, 6])
        pay = R.choice(range(500, 3001, 50))
        b1 = P * (1 + r / 1200) - pay
        q = "An annuity of %s earns %s p.a. compounding monthly and pays out %s per month. Which recurrence relation models the balance A%s?" % (money(P), pct(r), money(pay), sub("n")) 
        a = "A%s = %s A%s − %s" % (sub("n+1"), num(1 + r / 1200, 4), sub("n"), money(pay))
        ws = ["A%s = %s A%s + %s" % (sub("n+1"), num(1 + r / 1200, 4), sub("n"), money(pay)),
              "A%s = %s A%s − %s" % (sub("n+1"), num(1 + r / 100, 4), sub("n"), money(pay)),
              "A%s = %s A%s − %s" % (sub("n+1"), num(r / 1200, 4), sub("n"), money(pay))]
        e = "Each month the balance grows by r ÷ 12 = %s%% and then the payment %s is taken out. After one month the balance is %s." % (num(r / 12, 2), money(pay), money(b1))
    return it(q, a, ws, e, R)


def rec_effective(R, lv):
    r = R.choice([4, 4.8, 5, 6, 7.2, 8, 9, 12])
    k, nm = R.choice([(12, "monthly"), (4, "quarterly"), (52, "weekly"), (2, "half-yearly")])
    eff = ((1 + r / 100 / k) ** k - 1) * 100
    q = "What is the effective annual interest rate for %s p.a. compounding %s, to two decimal places?" % (pct(r), nm)
    a = "%.2f%%" % eff
    ws = ["%.2f%%" % r, "%.2f%%" % (r / k), "%.2f%%" % (((1 + r / 100) ** k - 1) * 100 / k), "%.2f%%" % (eff + 0.1)]
    e = "r_eff = (1 + r ÷ (100k))ᵏ − 1 = (1 + %s ÷ %d)%s − 1 = %s." % (num(r / 100, 4), k, "<sup>%d</sup>" % k, a)
    return it(q, a, ws, e, R)


RECURSION = [(3, rec_terms), (4, rec_model), (1, rec_effective)]


# ---------------------------------------------------------------- time series
SEASONS = [("quarter", ["Q1", "Q2", "Q3", "Q4"]), ("season", ["Summer", "Autumn", "Winter", "Spring"])]
WHAT = ["ice-cream sales ($’000)", "visitors to a national park (thousands)", "umbrella sales", "electricity use (MWh)", "sunscreen sales (units)",
        "ski-lift tickets sold (thousands)", "rainfall (mm)", "calls to a help line"]


def ts_moving(R, lv):
    xs = [R.randint(10, 90) for _ in range(R.choice([5, 6, 7]))]
    k = R.choice([3, 5]) if len(xs) >= 6 else 3
    i = R.randint(k // 2, len(xs) - 1 - k // 2)
    avg = sum(xs[i - k // 2:i + k // 2 + 1]) / k
    if abs(avg * 10 - round(avg * 10)) > 1e-9:
        avg_s = num(avg, 2)
    else:
        avg_s = num(avg, 1)
    data = ", ".join(str(x) for x in xs)
    q = "The values of a time series are %s. What is the %d-point moving mean centred on the value %d (term %d)?" % (data, k, xs[i], i + 1)
    ws = [num(sum(xs[i - k // 2 + 1:i + k // 2 + 2]) / k if i + k // 2 + 1 < len(xs) else sum(xs[i - k // 2 - 1:i + k // 2]) / k, 2),
          num(sum(xs) / len(xs), 2), num(sorted(xs[i - k // 2:i + k // 2 + 1])[k // 2], 2), num(sum(xs[i - k // 2:i + k // 2 + 1]) / (k - 1), 2)]
    e = "Average the %d values centred on term %d: (%s) ÷ %d = %s." % (k, i + 1, " + ".join(str(x) for x in xs[i - k // 2:i + k // 2 + 1]), k, avg_s)
    return it(q, avg_s, ws, e, R)


def ts_seasonal(R, lv):
    unit, names = R.choice(SEASONS)
    w = R.choice(WHAT)
    si = [R.choice([0.6, 0.7, 0.75, 0.8, 0.85, 0.9]) for _ in range(3)]
    si.append(round(4 - sum(si), 2))
    if not 0.5 < si[3] < 1.8:
        return None
    j = R.randrange(4)
    kind = R.choice(["missing", "deseason", "reseason", "meaning"])
    tbl = "".join("<th>%s</th>" % n for n in names)
    row = "".join("<td>%s</td>" % ("?" if (kind == "missing" and k == j) else num(si[k], 2)) for k in range(4))
    t = "<table class='sn-table'><tr><th></th>%s</tr><tr><th>Seasonal index</th>%s</tr></table>" % (tbl, row)
    if kind == "missing":
        q = "The seasonal indices for %s are shown. What is the missing index for %s?%s" % (w, names[j], t)
        a = num(si[j], 2)
        ws = [w for w in [num(1 - sum(si[k] for k in range(4) if k != j) / 3, 2), num(sum(si[k] for k in range(4) if k != j) / 3, 2), num(4 - sum(si[k] for k in range(4) if k != j) + 0.1, 2), "1", "1.2"] if not w.startswith("−")]
        e = "Seasonal indices add to the number of seasons, 4. So the missing index is 4 − (%s) = %s." % (" + ".join(num(si[k], 2) for k in range(4) if k != j), a)
    elif kind == "deseason":
        x = R.randint(20, 400)
        q = "The actual %s for %s was %d. Using the seasonal indices shown, what is the deseasonalised value, to one decimal place?%s" % (w, names[j], x, t)
        a = num(x / si[j], 1)
        ws = [num(x * si[j], 1), num(x - si[j], 1), num(x / si[j] + 10, 1), num(x * (2 - si[j]), 1)]
        e = "Deseasonalised value = actual ÷ seasonal index = %d ÷ %s = %s." % (x, num(si[j], 2), a)
    elif kind == "reseason":
        x = R.randint(20, 400)
        q = "A trend line predicts a deseasonalised %s of %d for %s. Using the seasonal indices shown, what is the predicted actual value, to one decimal place?%s" % (w, x, names[j], t)
        a = num(x * si[j], 1)
        ws = [num(x / si[j], 1), num(x + si[j], 1), num(x * si[j] + 10, 1), num(x * (2 - si[j]), 1)]
        e = "Actual = deseasonalised × seasonal index = %d × %s = %s." % (x, num(si[j], 2), a)
    else:
        p = round((si[j] - 1) * 100)
        if p == 0:
            return None
        q = "For %s the seasonal index for %s is %s. What does this mean?%s" % (w, names[j], num(si[j], 2), t)
        a = "%s values are %d%% %s the average for all seasons" % (names[j], abs(p), "above" if p > 0 else "below")
        ws = ["%s values are %d%% %s the average for all seasons" % (names[j], abs(p), "below" if p > 0 else "above"),
              "%s values are %s%% of the yearly total" % (names[j], num(si[j] * 100 / 4, 1)),
              "%s values are %s times the previous season" % (names[j], num(si[j], 2))]
        e = "A seasonal index of %s means the season is %s%% of the seasonal average, so %d%% %s it." % (num(si[j], 2), num(si[j] * 100, 0), abs(p), "above" if p > 0 else "below")
    return it(q, a, ws, e, R)


def ts_trend(R, lv):
    w = R.choice(WHAT)
    a0 = R.randint(20, 300)
    b = R.choice([-5, -4, -3, -2, 1.5, 2, 2.5, 3, 4, 6, 8])
    t = R.randint(8, 30)
    if a0 + b * t <= 0:
        return None
    q = "The trend in %s is modelled by y = %s %s %s t, where t is the time period. What is the predicted value for t = %d?" % (w, a0, "+" if b > 0 else "−", num(abs(b)), t)
    a = num(a0 + b * t, 1)
    ws = [num(a0 * b * t, 1), num(a0 + b * (t - 1), 1), num(b + a0 * t, 1), num(a0 - b * t, 1)]
    e = "Substitute t = %d: %d %s %s × %d = %s." % (t, a0, "+" if b > 0 else "−", num(abs(b)), t, a)
    return it(q, a, ws, e, R)


def ts_feature(R, lv):
    rows = [("a regular rise and fall at the same time each year", "seasonality"),
            ("a general increase or decrease over a long time", "a trend"),
            ("rises and falls over periods longer than a year", "cycles"),
            ("unpredictable ups and downs with no pattern", "irregular (random) variation"),
            ("a single value far from the rest of the series", "an outlier"),
            ("a sudden jump to a new level that stays there", "a structural change")]
    d, a = R.choice(rows)
    w = R.choice(WHAT)
    q = "A time plot of %s shows %s. Which feature is this?" % (w, d)
    ws = [x for _, x in rows if x != a]
    R.shuffle(ws)
    e = "%s: %s." % (a[0].upper() + a[1:], d)
    return it(q, a, ws, e, R)


TIMESERIES = [(3, ts_moving), (4, ts_seasonal), (2, ts_trend), (2, ts_feature)]


# ---------------------------------------------------------------- matrices
def mat_html(M):
    cells = "".join("<span>%s</span>" % num(x) for r in M for x in r)
    return "<span class='mx m%d'>%s</span>" % (len(M[0]), cells)


def mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def mat_order(R, lv):
    m, n = R.randint(1, 4), R.randint(1, 4)
    p = R.randint(1, 4)
    kind = R.choice(["order", "product"])
    if kind == "order":
        A = [[R.randint(-5, 9) for _ in range(n)] for _ in range(m)]
        q = "What is the order of this matrix? %s" % mat_html(A)
        a = "%d × %d" % (m, n)
        ws = ["%d × %d" % (n, m), "%d" % (m * n), "%d × %d" % (m, m), "%d × %d" % (n, n)]
        e = "Order = rows × columns = %d × %d." % (m, n)
    else:
        q = "A is a %d × %d matrix and B is a %d × %d matrix. What is the order of AB?" % (m, n, n, p)
        a = "%d × %d" % (m, p)
        ws = ["%d × %d" % (n, n), "%d × %d" % (p, m), "%d × %d" % (m, n), "AB is not defined"]
        e = "The inner numbers match (%d), so AB exists and its order is the outer numbers: %d × %d." % (n, m, p)
    return it(q, a, ws, e, R)


def mat_product(R, lv):
    n = 2 if lv < 0.5 else R.choice([2, 3])
    A = [[R.randint(-4, 6) for _ in range(n)] for _ in range(2)]
    B = [[R.randint(-4, 6) for _ in range(2)] for _ in range(n)]
    C = mul(A, B)
    i, j = R.randrange(2), R.randrange(2)
    q = "A = %s and B = %s. What is the element in row %d, column %d of AB?" % (mat_html(A), mat_html(B), i + 1, j + 1)
    a = num(C[i][j])
    ws = [num(sum(A[i][k] * B[j][k] for k in range(n)) if n == 2 else C[i][j] + 1), num(sum(A[k][i] * B[k][j] for k in range(min(2, n))) if n == 2 else C[i][j] - 2),
          num(A[i][j] * B[i][j]), num(C[j][i] if C[j][i] != C[i][j] else C[i][j] + 3), num(sum(A[i]) + sum(r[j] for r in B))]
    e = "Row %d of A times column %d of B: %s = %s." % (i + 1, j + 1, " + ".join("%s × %s" % (num(A[i][k]), num(B[k][j])) for k in range(n)), a)
    return it(q, a, ws, e, R)


def mat_det(R, lv):
    while True:
        a, b, c, d = [R.randint(-6, 9) for _ in range(4)]
        det = a * d - b * c
        if det:
            break
    A = [[a, b], [c, d]]
    kind = R.choice(["det", "inv"]) if lv > 0.3 else "det"
    if kind == "det":
        q = "What is the determinant of %s?" % mat_html(A)
        ans = num(det)
        ws = [num(a * d + b * c), num(a * b - c * d), num(-det), num(a + d)]
        e = "det = ad − bc = %s × %s − %s × %s = %s." % (num(a), num(d), num(b), num(c), ans)
    else:
        def f(x):
            v = Fraction(x, det)
            return num(v.numerator) if v.denominator == 1 else ("−" if v < 0 else "") + "%d/%d" % (abs(v.numerator), v.denominator)
        i, j = R.randrange(2), R.randrange(2)
        adj = [[d, -b], [-c, a]]
        q = "What is the element in row %d, column %d of the inverse of %s?" % (i + 1, j + 1, mat_html(A))
        ans = f(adj[i][j])
        ws = [f(-adj[i][j]), f(A[i][j]), f([[a, b], [c, d]][1 - i][1 - j]), num(adj[i][j]), f(adj[j][i]) if adj[j][i] != adj[i][j] else f(adj[i][j] + 1)]
        e = "A⁻¹ = (1 ÷ det) × [d −b; −c a], with det = %s. The element is %s ÷ %s = %s." % (num(det), num(adj[i][j]), num(det), ans)
    return it(q, ans, ws, e, R)


PLACES = [("Ballarat", "Bendigo"), ("Geelong", "Torquay"), ("the park", "the beach"), ("Plan A", "Plan B"), ("the café", "the canteen")]


def mat_transition(R, lv):
    A, B = R.choice(PLACES)
    p = R.choice([0.6, 0.7, 0.75, 0.8, 0.85, 0.9])
    q2 = R.choice([0.5, 0.6, 0.7, 0.8, 0.9])
    nA = R.choice(range(200, 2001, 100))
    nB = R.choice(range(200, 2001, 100))
    T = [[p, 1 - q2], [1 - p, q2]]
    tbl = ("<table class='sn-table'><tr><th></th><th>this week %s</th><th>this week %s</th></tr>"
           "<tr><th>next week %s</th><td>%s</td><td>%s</td></tr><tr><th>next week %s</th><td>%s</td><td>%s</td></tr></table>"
           % (A, B, A, num(p), num(1 - q2), B, num(1 - p), num(q2)))
    kind = R.choice(["next", "two", "steady", "meaning"])
    if kind == "next":
        v = p * nA + (1 - q2) * nB
        q = "Each week %d people choose %s and %d choose %s. The transition matrix is shown. How many choose %s next week?%s" % (nA, A, nB, B, A, tbl)
        a = num(round(v))
        ws = [num(round(p * nA + q2 * nB)), num(round(p * nA)), num(round((1 - p) * nA + q2 * nB)), num(nA)]
        e = "Next week %s = %s × %d + %s × %d = %s." % (A, num(p), nA, num(1 - q2), nB, a)
    elif kind == "two":
        S = [nA, nB]
        for _ in range(2):
            S = [T[0][0] * S[0] + T[0][1] * S[1], T[1][0] * S[0] + T[1][1] * S[1]]
        S1 = [T[0][0] * nA + T[0][1] * nB, T[1][0] * nA + T[1][1] * nB]
        q = "Now %d people choose %s and %d choose %s. Using the transition matrix shown, how many choose %s in two weeks, to the nearest whole number?%s" % (nA, A, nB, B, A, tbl)
        a = num(round(S[0]))
        ws = [num(round(S1[0])), num(round(S[1])), num(round(p * p * nA + (1 - q2) ** 2 * nB)), num(round(S[0]) + 10)]
        e = "S%s = TS%s gives %s, %s. Then S%s = TS%s gives %s for %s." % (sub("1"), sub("0"), num(S1[0], 1), num(S1[1], 1), sub("2"), sub("1"), a, A)
    elif kind == "steady":
        tot = nA + nB
        sA = tot * (1 - q2) / ((1 - p) + (1 - q2))
        q = "There are %d people in total, moving between %s and %s with the transition matrix shown. In the long run, about how many choose %s?%s" % (tot, A, B, A, tbl)
        a = num(round(sA))
        ws = [num(round(tot * p)), num(round(tot / 2)), num(round(tot - sA)), num(round(tot * (1 - p) / ((1 - p) + (1 - q2))))]
        e = "At steady state the numbers moving each way are equal: %s × S_A = %s × S_B. So S_A = %d × %s ÷ (%s + %s) ≈ %s." % (num(1 - p), num(1 - q2), tot, num(1 - q2), num(1 - p), num(1 - q2), a)
    else:
        q = "In the transition matrix shown, what does the value %s in row 2, column 1 mean?%s" % (num(1 - p), tbl)
        a = "%s%% of those at %s this week go to %s next week" % (num((1 - p) * 100), A, B)
        ws = ["%s%% of those at %s this week go to %s next week" % (num((1 - p) * 100), B, A),
              "%s%% of those at %s this week stay at %s" % (num((1 - p) * 100), A, A),
              "%s%% of all people are at %s next week" % (num((1 - p) * 100), B)]
        e = "Columns are this week, rows are next week. Row 2 (next week %s), column 1 (this week %s)." % (B, A)
    return it(q, a, ws, e, R)


def mat_comm(R, lv):
    n = 4
    names = R.sample(["A", "B", "C", "D", "E"], n)
    M = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j and R.random() < 0.45:
                M[i][j] = 1
    M2 = mul(M, M)
    i, j = R.sample(range(n), 2)
    tbl = "<table class='sn-table'><tr><th></th>%s</tr>%s</table>" % ("".join("<th>%s</th>" % x for x in names),
                                                                           "".join("<tr><th>%s</th>%s</tr>" % (names[r], "".join("<td>%d</td>" % M[r][c] for c in range(n))) for r in range(n)))
    kind = R.choice(["one", "two", "total"])
    if kind == "one":
        q = "In the communication matrix shown, a 1 means the row person can send a message directly to the column person. How many people can %s send a message to directly?%s" % (names[i], tbl)
        a = num(sum(M[i]))
        ws = [num(sum(M[r][i] for r in range(n))), num(sum(M[i]) + 1), num(n - 1 - sum(M[i])), num(sum(M2[i]))]
        e = "Add row %s: %s." % (names[i], a)
    elif kind == "two":
        q = "In the communication matrix shown, how many ways can %s send a message to %s through exactly one other person (a two-step link)?%s" % (names[i], names[j], tbl)
        a = num(M2[i][j])
        ws = [num(M[i][j]), num(M2[j][i]) if M2[j][i] != M2[i][j] else num(M2[i][j] + 1), num(M2[i][j] + M[i][j] + 1), num(sum(M2[i]))]
        e = "Two-step links are the elements of M². Row %s times column %s gives %s." % (names[i], names[j], a)
    else:
        q = "In the communication matrix shown, what is the total number of one-step links?%s" % tbl
        a = num(sum(map(sum, M)))
        ws = [num(sum(map(sum, M2))), num(sum(map(sum, M)) // 2 if sum(map(sum, M)) % 2 == 0 else sum(map(sum, M)) + 2), num(n * (n - 1)), num(sum(map(sum, M)) + 1)]
        e = "Count every 1 in the matrix: %s." % a
    return it(q, a, ws, e, R)


MATRICES = [(2, mat_order), (3, mat_product), (2, mat_det), (4, mat_transition), (2, mat_comm)]


# ---------------------------------------------------------------- regression
CTX = [("hours of study", "test score"), ("daily temperature (°C)", "drinks sold"), ("age of a car (years)", "price ($’000)"),
       ("arm span (cm)", "height (cm)"), ("rainfall (mm)", "crop yield (t)"), ("distance from the coast (km)", "house price ($’000)"),
       ("hours of training per week", "100 m time (s)"), ("screen time (hours)", "hours of sleep")]


def reg(R, lv):
    xn, yn = R.choice(CTX)
    a = R.randint(10, 80)
    b = R.choice([-3.5, -2, -1.5, -0.8, 0.5, 1.2, 1.5, 2, 2.5, 4])
    kind = R.choice(["predict", "residual", "slope", "r2", "intercept", "extrap"])
    eq = "%s = %s %s %s × %s" % (yn, a, "+" if b > 0 else "−", num(abs(b)), xn)
    if kind == "predict":
        x = R.randint(2, 30)
        q = "The least squares line is %s. What is the predicted %s when %s is %d?" % (eq, yn, xn, x)
        ans = num(a + b * x, 1)
        ws = [num(a * b * x, 1), num(b + a * x, 1), num(a - b * x, 1), num(a + b * (x + 1), 1)]
        e = "Substitute: %d %s %s × %d = %s." % (a, "+" if b > 0 else "−", num(abs(b)), x, ans)
    elif kind == "residual":
        x = R.randint(2, 30)
        y = round(a + b * x + R.choice([-6, -4, -3, -2, 2, 3, 5, 7]), 1)
        p = a + b * x
        q = "The least squares line is %s. One data point has %s %d and %s %s. What is its residual?" % (eq, xn, x, yn, num(y, 1))
        ans = num(y - p, 1)
        ws = [num(p - y, 1), num(p, 1), num(y, 1), num(abs(y - p) + 1, 1)]
        e = "Residual = actual − predicted = %s − %s = %s." % (num(y, 1), num(p, 1), ans)
    elif kind == "slope":
        q = "The least squares line is %s. Which statement interprets the slope?" % eq
        ans = "%s %s by %s, on average, for each 1 increase in %s" % (yn[0].upper() + yn[1:], "increases" if b > 0 else "decreases", num(abs(b)), xn)
        ws = ["%s %s by %s, on average, for each 1 increase in %s" % (yn[0].upper() + yn[1:], "decreases" if b > 0 else "increases", num(abs(b)), xn),
              "%s %s by %d, on average, for each 1 increase in %s" % (yn[0].upper() + yn[1:], "increases" if b > 0 else "decreases", a, xn),
              "%s %s by %s, on average, for each 1 increase in %s" % (xn[0].upper() + xn[1:], "increases" if b > 0 else "decreases", num(abs(b)), yn)]
        e = "The slope %s is the change in %s for each 1-unit increase in %s." % (num(b), yn, xn)
    elif kind == "r2":
        r = R.choice([0.5, 0.6, 0.7, 0.8, 0.85, 0.9, 0.95]) * (1 if b > 0 else -1)
        q = "For %s and %s, r = %s. What percentage of the variation in %s is explained by the variation in %s?" % (xn, yn, num(r), yn, xn)
        ans = "%s%%" % num(r * r * 100, 1)
        ws = ["%s%%" % num(abs(r) * 100, 1), "%s%%" % num((1 - r * r) * 100, 1), "%s%%" % num(abs(r) * 50, 1), "%s%%" % num(r * r * 10, 1)]
        e = "The coefficient of determination is r² = %s² = %s, so %s of the variation is explained." % (num(r), num(r * r, 4), ans)
    elif kind == "intercept":
        q = "The least squares line is %s. Which statement interprets the intercept?" % eq
        ans = "When %s is 0, the predicted %s is %d" % (xn, yn, a)
        ws = ["When %s is 0, the predicted %s is %s" % (xn, yn, num(b)), "When %s is 0, the predicted %s is %d" % (yn, xn, a),
              "%s changes by %d for each 1 increase in %s" % (yn[0].upper() + yn[1:], a, xn)]
        e = "The intercept is the predicted value of the response variable when the explanatory variable is 0."
    else:
        lo, hi = R.randint(1, 5), R.randint(12, 20)
        x = R.choice([hi + R.randint(10, 30), R.randint(lo + 1, hi - 1)])
        out = x > hi
        q = "A least squares line for %s and %s was found from data with %s between %d and %d. Using it to predict %s for %s = %d is…" % (xn, yn, xn, lo, hi, yn, xn, x)
        ans = "extrapolation, so the prediction is less reliable" if out else "interpolation, so the prediction is reasonable"
        ws = ["interpolation, so the prediction is reasonable" if out else "extrapolation, so the prediction is less reliable",
              "extrapolation, so the prediction is exact" if out else "interpolation, so the prediction is exact",
              "not possible, because the residuals are unknown"]
        e = "%d is %s the range of the data (%d to %d), so this is %s." % (x, "outside" if out else "inside", lo, hi, "extrapolation" if out else "interpolation")
    return it(q, ans, ws, e, R)


REGRESSION = [(1, reg)]


# ---------------------------------------------------------------- sample proportions and confidence intervals
WHO = [("students", "who", "walk to school"), ("voters", "who", "support a new park"), ("phones in a batch", "that", "are faulty"),
       ("adults", "who", "own a pet"), ("seeds", "that", "germinate"), ("customers", "who", "pay by card"), ("trees in a forest", "that", "have a disease")]


def prop(R, lv):
    who, rel, vp = R.choice(WHO)
    what = "%s %s %s" % (who, rel, vp)
    n = R.choice([50, 80, 100, 120, 150, 200, 250, 400, 500, 1000])
    x = R.randint(int(n * 0.1), int(n * 0.9))
    ph = x / n
    se = math.sqrt(ph * (1 - ph) / n)
    kind = R.choice(["phat", "se", "ci", "me", "wider", "include"]) if lv > 0.25 else R.choice(["phat", "se"])
    if kind == "phat":
        q = "In a random sample of %d %s, %d %s. What is the sample proportion p̂ of %s %s %s?" % (n, who, x, vp, who.split()[0], rel, vp)
        a = num(ph, 4)
        ws = [num(x / (n - x), 4), num((n - x) / n, 4), num(x / 100, 4) if n != 100 else num(ph + 0.05, 4), num(1 / x, 4)]
        e = "p̂ = x ÷ n = %d ÷ %d = %s." % (x, n, a)
    elif kind == "se":
        q = "A sample of %d gives p̂ = %s for the proportion of %s. What is the estimated standard error of p̂, to three decimal places?" % (n, num(ph, 4), what)
        a = "%.3f" % se
        ws = ["%.3f" % (ph * (1 - ph) / n), "%.3f" % math.sqrt(ph / n), "%.3f" % (math.sqrt(ph * (1 - ph)) / n), "%.3f" % math.sqrt(ph * (1 - ph) / (n - 1) + 0.001)]
        e = "SE = √(p̂(1 − p̂) ÷ n) = √(%s × %s ÷ %d) = %s." % (num(ph, 4), num(1 - ph, 4), n, a)
    elif kind in ("ci", "me"):
        z = 1.96
        lo, hi = ph - z * se, ph + z * se
        if kind == "ci":
            q = "A sample of %d gives p̂ = %s for the proportion of %s. What is an approximate 95%% confidence interval for p, to three decimal places?" % (n, num(ph, 4), what)
            a = "(%.3f, %.3f)" % (lo, hi)
            ws = ["(%.3f, %.3f)" % (ph - se, ph + se), "(%.3f, %.3f)" % (ph - 2.58 * se, ph + 2.58 * se), "(%.3f, %.3f)" % (ph - z * se / math.sqrt(n), ph + z * se / math.sqrt(n)),
                  "(%.3f, %.3f)" % (ph - z * math.sqrt(ph / n), ph + z * math.sqrt(ph / n))]
            e = "p̂ ± 1.96 × SE, with SE = %.4f: %s ± %.4f = %s." % (se, num(ph, 4), z * se, a)
        else:
            q = "A sample of %d gives p̂ = %s for the proportion of %s. What is the margin of error for an approximate 95%% confidence interval, to three decimal places?" % (n, num(ph, 4), what)
            a = "%.3f" % (z * se)
            ws = ["%.3f" % se, "%.3f" % (2.58 * se), "%.3f" % (z * se * 2), "%.3f" % (z * ph * (1 - ph) / n)]
            e = "Margin of error = 1.96 × √(p̂(1 − p̂) ÷ n) = 1.96 × %.4f = %s." % (se, a)
    elif kind == "wider":
        k = R.choice([4, 9, 16])
        q = "A survey of %d people gives an approximate 95%% confidence interval for a proportion. If the sample size were %d times as large, with the same p̂, the width of the interval would be…" % (n, k)
        a = "divided by %d" % int(math.sqrt(k))
        ws = ["divided by %d" % k, "multiplied by %d" % int(math.sqrt(k)), "unchanged"]
        e = "The width is proportional to 1 ÷ √n. Multiplying n by %d divides the width by √%d = %d." % (k, k, int(math.sqrt(k)))
    else:
        lo, hi = ph - 1.96 * se, ph + 1.96 * se
        claim = R.choice([round(lo - 0.05, 2), round(hi + 0.05, 2), round(ph, 2)])
        if not 0.01 <= claim <= 0.99:
            return None
        inside = lo <= claim <= hi
        q = ("A sample of %d gives the approximate 95%% confidence interval (%.3f, %.3f) for the proportion of %s. A report claims the proportion is %s. What can be said?"
             % (n, lo, hi, what, num(claim, 2)))
        a = "The claim is consistent with the data, because %s is inside the interval" % num(claim, 2) if inside else "The data do not support the claim, because %s is outside the interval" % num(claim, 2)
        ws = ["The data do not support the claim, because %s is outside the interval" % num(claim, 2) if inside else "The claim is consistent with the data, because %s is inside the interval" % num(claim, 2),
              "The claim is proved true, because the interval is 95% certain",
              "The claim must be false, because p̂ is not %s" % num(claim, 2)]
        e = "Values inside a 95%% confidence interval are plausible values of p; values outside it are not well supported. %s is %s (%.3f, %.3f)." % (num(claim, 2), "inside" if inside else "outside", lo, hi)
    return it(q, a, ws, e, R)


PROPORTION = [(1, prop)]

MAKERS = {"recursion": RECURSION, "timeseries": TIMESERIES, "matrices": MATRICES, "regression": REGRESSION, "proportion": PROPORTION,
          "vfinance": FINANCE, "vnetworks": NETWORKS, "vtrigid": TRIGID}


# ---------------------------------------------------------------- Earth geometry (QCE General Mathematics, WACE)
CITIES = [("Brisbane", -27, 153), ("Perth", -32, 116), ("Darwin", -12, 131), ("Hobart", -43, 147), ("Tokyo", 36, 140), ("Jakarta", -6, 107),
          ("Singapore", 1, 104), ("Lima", -12, -77), ("Cairo", 30, 31), ("Bangkok", 14, 100), ("Manila", 15, 121), ("Nairobi", -1, 37),
          ("Lagos", 6, 3), ("Santiago", -33, -71), ("Madrid", 40, -4), ("Mexico City", 19, -99)]
RE = 6400


def deg(lat, lon):
    return "%d°%s %d°%s" % (abs(lat), "S" if lat < 0 else "N", abs(lon), "W" if lon < 0 else "E")


def eg(R, lv):
    kind = R.choice(["meridian", "meridian", "equator", "time", "time", "parallel"]) if lv > 0.3 else R.choice(["meridian", "time"])
    if kind == "meridian":
        lon = R.choice(range(100, 160, 5))
        a, b = R.sample(range(-60, 61, 5), 2)
        d = abs(a - b)
        dist = d / 360 * 2 * math.pi * RE
        q = "Two places lie on the same meridian, %d°E, at latitudes %s and %s. Using a radius of %d km for the Earth, what is the distance between them along the meridian, to the nearest km?" % (
            lon, deg(a, lon).split()[0], deg(b, lon).split()[0], RE)
        ans = "%s km" % au_n(round(dist))
        wd = abs(abs(a) - abs(b)) if a * b < 0 else abs(a + b)
        wd = wd or 2 * d
        ws = ["%s km" % au_n(round(wd / 360 * 2 * math.pi * RE)), "%s km" % au_n(round(d / 360 * math.pi * RE)), "%s km" % au_n(round(d * 111.2 * 2)),
              "%s km" % au_n(round(d / 180 * 2 * math.pi * RE))]
        e = "The angle between them is %d°. Distance = %d ÷ 360 × 2π × %d ≈ %s." % (d, d, RE, ans)
    elif kind == "equator":
        a, b = R.sample(range(-170, 181, 10), 2)
        d = abs(a - b)
        if d > 180:
            d = 360 - d
        q = "Two places on the equator are at longitudes %d°%s and %d°%s. What is the shortest distance between them along the equator, to the nearest km? (Radius %d km.)" % (
            abs(a), "W" if a < 0 else "E", abs(b), "W" if b < 0 else "E", RE)
        ans = "%s km" % au_n(round(d / 360 * 2 * math.pi * RE))
        ws = ["%s km" % au_n(round((360 - d) / 360 * 2 * math.pi * RE)), "%s km" % au_n(round(abs(abs(a) - abs(b)) / 360 * 2 * math.pi * RE)) if abs(abs(a) - abs(b)) != d else "%s km" % au_n(round(d / 360 * math.pi * RE)),
              "%s km" % au_n(round(d * 60)), "%s km" % au_n(round(d / 180 * 2 * math.pi * RE))]
        e = "The difference in longitude is %d°. Distance = %d ÷ 360 × 2π × %d ≈ %s." % (d, d, RE, ans)
    elif kind == "parallel":
        lat = R.choice([20, 25, 30, 35, 40, 45, 50, 60])
        a, b = R.sample(range(0, 181, 10), 2)
        d = abs(a - b)
        r = RE * math.cos(math.radians(lat))
        q = "Two places are both at latitude %d°S, at longitudes %d°E and %d°E. What is the distance between them along the parallel of latitude, to the nearest km? (Radius %d km.)" % (lat, a, b, RE)
        ans = "%s km" % au_n(round(d / 360 * 2 * math.pi * r))
        ws = ["%s km" % au_n(round(d / 360 * 2 * math.pi * RE)), "%s km" % au_n(round(d / 360 * 2 * math.pi * RE * math.sin(math.radians(lat)))),
              "%s km" % au_n(round(d / 360 * 2 * math.pi * r * 2)), "%s km" % au_n(round(d / 360 * math.pi * r))]
        e = "The radius of the small circle is %d cos %d° ≈ %s km. Distance = %d ÷ 360 × 2π × %s ≈ %s." % (RE, lat, au_n(round(r)), d, au_n(round(r)), ans)
    else:
        (n1, la1, lo1), (n2, la2, lo2) = R.sample(CITIES, 2)
        diff = (lo1 - lo2) / 15
        h = R.randint(1, 22)
        hh = h - diff
        if abs(diff - round(diff)) > 1e-9:
            return None
        q = "Using 15° of longitude for each hour, and ignoring daylight saving, it is %d:00 in %s (%s). What is the time in %s (%s)?" % (h, n1, deg(la1, lo1), n2, deg(la2, lo2))

        def clock(x):
            x = int(round(x))
            day = "" if 0 <= x < 24 else (" the previous day" if x < 0 else " the next day")
            return "%d:00%s" % (x % 24, day)
        ans = clock(hh)
        ws = [clock(h + diff), clock(h - diff * 2), clock(hh + 1), clock(h)]
        e = "The longitudes differ by %d°, which is %d ÷ 15 = %s hours. %s is %s, so the time there is %s." % (
            abs(lo1 - lo2), abs(lo1 - lo2), num(abs(diff)), n2, "west (behind)" if lo2 < lo1 else "east (ahead)", ans)
    return it(q, ans, ws, e, R)


def au_n(n):
    s = str(int(n))
    if len(s) <= 4:
        return s
    out = ""
    while len(s) > 3:
        out = NB + s[-3:] + out
        s = s[:-3]
    return s + out


MAKERS["earthgeo"] = [(1, eg)]
