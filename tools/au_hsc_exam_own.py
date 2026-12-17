# -*- coding: utf-8 -*-
"""Own makers for the HSC practice (au/hsc): f(R, lv) -> {q, c, a, e}. Registered in uk_gcse_own.MAKERS by au_hsc_exam.
  finance   simple and compound interest, depreciation, annuities, loans, credit cards, dividend yield, inflation (Standard 2, Advanced)
  networks  degree, Euler trails and circuits, shortest paths, minimum spanning trees, critical path analysis (Standard 2)
"""
import heapq
import math

NB = "\u00a0"
NAMES = ["Charlotte", "Isla", "Mia", "Amelia", "Harper", "Chloe", "Ruby", "Mei", "Zara", "Matilda", "Sienna", "Priya",
         "Oliver", "Jack", "Noah", "William", "Lachlan", "Liam", "Aarav", "Kai", "Cooper", "Ethan", "Hamish", "Tom"]


def it(q, a, ws, e, R):
    ws = [w for w in dict.fromkeys(ws) if w != a][:3]
    if len(ws) < 3:
        return None
    c = [a] + ws
    R.shuffle(c)
    return {"q": q, "c": c, "a": c.index(a), "e": e}


def grp(n):
    s = str(n)
    if len(s) <= 4:
        return s
    out = ""
    while len(s) > 3:
        out = NB + s[-3:] + out
        s = s[:-3]
    return s + out


def money(x, cents=True):
    x = round(x + 1e-9, 2)
    if not cents or abs(x - round(x)) < 0.005:
        return "$" + grp(int(round(x)))
    w = int(x)
    return "$" + grp(w) + ".%02d" % int(round((x - w) * 100))


def pct(r):
    s = ("%.2f" % r).rstrip("0").rstrip(".")
    return s + "%"


# ---------------------------------------------------------------- finance
def _near(R, v, fs):
    """distinct wrong money values from the given factors"""
    return [money(v * f) for f in fs]


def fin_simple(R, lv):
    P = R.choice(range(2000, 40001, 500))
    r = R.choice([2.5, 3, 3.5, 4, 4.25, 4.5, 5, 5.5, 6, 6.5, 7])
    n = R.choice([2, 3, 4, 5, 6, 8, 10])
    nm = R.choice(NAMES)
    I = P * r / 100 * n
    FV = P * (1 + r / 100) ** n
    ask = R.random() < 0.5
    if ask:
        q = "%s invests %s at %s p.a. simple interest for %d years. How much interest is earned?" % (nm, money(P), pct(r), n)
        a = money(I)
        ws = [money(FV - P), money(P + I), money(P * r / 100), money(I * 12)]
        e = "Simple interest: I = Prn = %s × %s × %d = %s. Compound interest would give %s, which is not asked for." % (money(P), str(r / 100), n, a, money(FV - P))
    else:
        q = "%s invests %s at %s p.a. simple interest for %d years. What is the total value of the investment at the end?" % (nm, money(P), pct(r), n)
        a = money(P + I)
        ws = [money(I), money(FV), money(P + P * r / 100), money(P + I / n * (n - 1))]
        e = "I = Prn = %s, so the value is P + I = %s + %s = %s." % (money(I), money(P), money(I), a)
    return it(q, a, ws, e, R)


PER = [("annually", 1), ("half-yearly", 2), ("quarterly", 4), ("monthly", 12)]


def fin_compound(R, lv):
    P = R.choice(range(1000, 50001, 500))
    r = R.choice([3, 3.6, 4, 4.8, 5, 6, 7.2, 8])
    yrs = R.choice([2, 3, 4, 5, 6, 8, 10])
    word, k = R.choice(PER if lv > 0.3 else PER[:2])
    n = yrs * k
    i = r / 100 / k
    FV = P * (1 + i) ** n
    nm = R.choice(NAMES)
    if R.random() < 0.6:
        q = "%s invests %s at %s p.a. interest compounded %s for %d years. What is the future value of the investment?" % (nm, money(P), pct(r), word, yrs)
        a = money(FV)
        ws = [money(P * (1 + r / 100) ** yrs) if k > 1 else money(P * (1 + r / 100 / 12) ** (12 * yrs)), money(P * (1 + r / 100 * yrs)),
              money(P * (1 + r / 100) ** n), money(FV - P)]
        e = "FV = PV(1 + r)ⁿ with r = %s ÷ %d per period and n = %d × %d = %d periods: FV = %s × (1 + %s)^%d = %s." % (pct(r), k, yrs, k, n, money(P), ("%.6f" % i).rstrip("0"), n, a)
    else:
        q = "%s invests %s at %s p.a. interest compounded %s for %d years. How much interest is earned?" % (nm, money(P), pct(r), word, yrs)
        a = money(FV - P)
        ws = [money(FV), money(P * r / 100 * yrs), money(P * (1 + r / 100) ** n - P), money((FV - P) / yrs)]
        e = "FV = %s × (1 + %s)^%d = %s, so the interest is FV − PV = %s." % (money(P), ("%.6f" % i).rstrip("0"), n, money(FV), a)
    return it(q, a, ws, e, R)


def fin_present(R, lv):
    FV = R.choice(range(5000, 80001, 1000))
    r = R.choice([3, 4, 4.5, 5, 6, 8])
    yrs = R.choice([3, 4, 5, 6, 8, 10])
    word, k = R.choice(PER)
    n = yrs * k
    i = r / 100 / k
    PV = FV / (1 + i) ** n
    nm = R.choice(NAMES)
    q = "%s wants to have %s in %d years. How much must be invested now at %s p.a. compounded %s? (Answer to the nearest cent.)" % (nm, money(FV), yrs, pct(r), word)
    a = money(PV)
    ws = [money(FV * (1 + i) ** -yrs), money(FV / (1 + r / 100 * yrs)), money(FV * (1 - i) ** n), money(FV / (1 + r / 100) ** n)]
    e = "PV = FV ÷ (1 + r)ⁿ = %s ÷ (1 + %s)^%d = %s." % (money(FV), ("%.6f" % i).rstrip("0"), n, a)
    return it(q, a, ws, e, R)


def fin_dep(R, lv):
    V0 = R.choice(range(8000, 90001, 1000))
    n = R.choice([2, 3, 4, 5, 6])
    nm = R.choice(["car", "ute", "tractor", "laptop", "coffee machine", "boat", "printer", "forklift"])
    if R.random() < 0.45:
        D = R.choice(range(500, int(V0 / (n + 1)), 250)) if V0 / (n + 1) > 750 else 500
        S = V0 - D * n
        q = "A %s bought for %s depreciates by %s each year (straight-line). What is its salvage value after %d years?" % (nm, money(V0), money(D), n)
        a = money(S)
        ws = [money(V0 - D), money(V0 - D * (n + 1)), money(D * n), money(V0 * (1 - D / V0) ** n)]
        e = "Straight-line depreciation: S = V₀ − Dn = %s − %s × %d = %s." % (money(V0), money(D), n, a)
    else:
        r = R.choice([10, 12, 15, 18, 20, 22.5, 25, 30])
        S = V0 * (1 - r / 100) ** n
        q = "A %s bought for %s depreciates at %s p.a. (declining balance). What is its value after %d years? (Answer to the nearest dollar.)" % (nm, money(V0), pct(r), n)
        a = money(S, False)
        ws = [money(V0 * (1 - r / 100 * n), False), money(V0 * (1 + r / 100) ** n, False), money(V0 - S, False), money(V0 * (1 - r / 100) ** (n - 1), False)]
        e = "Declining balance: S = V₀(1 − r)ⁿ = %s × (1 − %s)^%d = %s." % (money(V0), str(r / 100), n, a)
    return it(q, a, ws, e, R)


def fin_annuity_fv(R, lv):
    M = R.choice(range(100, 3001, 50))
    r = R.choice([3, 4, 4.8, 5, 6, 7.2])
    yrs = R.choice([5, 8, 10, 15, 20, 25])
    word, k = R.choice([("annually", 1), ("quarterly", 4), ("monthly", 12)])
    n = yrs * k
    i = r / 100 / k
    FV = M * ((1 + i) ** n - 1) / i
    nm = R.choice(NAMES)
    per = {1: "year", 4: "quarter", 12: "month"}[k]
    q = "%s deposits %s at the end of each %s into an account earning %s p.a. compounded %s. What is the future value of this annuity after %d years?" % (
        nm, money(M), per, pct(r), word, yrs)
    a = money(FV)
    ws = [money(M * n), money(M * ((1 + i) ** n - 1) / i * (1 + i)), money(M * (1 + i) ** n), money(M * (1 - (1 + i) ** -n) / i)]
    e = "FV = M[(1 + r)ⁿ − 1] ÷ r with M = %s, r = %s, n = %d gives %s. Adding the deposits alone (%s) ignores the interest." % (
        money(M), ("%.6f" % i).rstrip("0"), n, a, money(M * n))
    return it(q, a, ws, e, R)


def fin_loan(R, lv):
    PV = R.choice(range(10000, 600001, 5000))
    r = R.choice([4.5, 5, 5.4, 6, 6.6, 7.2, 8.4, 9])
    yrs = R.choice([3, 4, 5, 10, 15, 20, 25, 30])
    k = 12
    n = yrs * k
    i = r / 100 / k
    M = PV * i / (1 - (1 + i) ** -n)
    what = "home loan" if PV > 150000 else R.choice(["car loan", "personal loan"])
    if R.random() < 0.55:
        q = "A %s of %s is repaid with equal monthly repayments over %d years at %s p.a. compounded monthly. What is the monthly repayment?" % (what, money(PV), yrs, pct(r))
        a = money(M)
        ws = [money(PV / n), money(PV * (1 + r / 100 * yrs) / n), money(PV * i), money(PV * (1 + i) ** n / n)]
        e = "M = PV × r ÷ [1 − (1 + r)⁻ⁿ] with r = %s and n = %d: M = %s. Dividing the loan by the number of payments (%s) leaves out the interest." % (
            ("%.6f" % i).rstrip("0"), n, a, money(PV / n))
    else:
        tot = M * n
        q = "A %s of %s is repaid at %s per month for %d years. How much interest is paid altogether?" % (what, money(PV), money(round(M, 2)), yrs)
        a = money(round(M, 2) * n - PV)
        ws = [money(round(M, 2) * n), money(PV * r / 100 * yrs), money(round(M, 2) * yrs * 12 / 2), money(round(M, 2) * n - PV * 1.1)]
        e = "Total repaid = %s × %d = %s; interest = total repaid − amount borrowed = %s." % (money(round(M, 2)), n, money(round(M, 2) * n), a)
    return it(q, a, ws, e, R)


def fin_annuity_pv(R, lv):
    M = R.choice(range(200, 5001, 100))
    r = R.choice([3, 4, 5, 6, 7])
    yrs = R.choice([5, 10, 15, 20, 25])
    word, k = R.choice([("annually", 1), ("monthly", 12)])
    n = yrs * k
    i = r / 100 / k
    PV = M * (1 - (1 + i) ** -n) / i
    per = {1: "year", 12: "month"}[k]
    q = "An annuity pays %s at the end of each %s for %d years. Interest is %s p.a. compounded %s. What is its present value?" % (money(M), per, yrs, pct(r), word)
    a = money(PV)
    ws = [money(M * n), money(M * ((1 + i) ** n - 1) / i), money(M * n / (1 + i) ** n), money(PV * (1 + i))]
    e = "PV = M[1 − (1 + r)⁻ⁿ] ÷ r with r = %s and n = %d: PV = %s." % (("%.6f" % i).rstrip("0"), n, a)
    return it(q, a, ws, e, R)


def fin_credit(R, lv):
    P = R.choice(range(120, 4001, 10)) + R.choice([0, 0.5, 0.95, 0.4])
    r = R.choice([15.99, 18.5, 19.99, 20.74, 21.99, 22.49])
    d = R.choice(range(12, 46))
    i = r / 100 / 365
    I = P * (1 + i) ** d - P
    q = "A credit card charges %s p.a. interest, compounded daily, from the date of purchase. A purchase of %s is paid off after %d days. How much interest is charged?" % (pct(r), money(P), d)
    a = money(I)
    ws = [money(P * r / 100), money(P * r / 100 * d / 30), money(P * (1 + r / 100 / 12) ** d - P), money(P * i)]
    e = "Daily rate = %s ÷ 365. I = P(1 + r)ⁿ − P = %s × (1 + %s ÷ 365)^%d − %s = %s." % (pct(r), money(P), str(r / 100), d, money(P), a)
    return it(q, a, ws, e, R)


def fin_shares(R, lv):
    price = R.choice(range(150, 9000, 5)) / 100
    k = R.random()
    if k < 0.5:
        div = round(price * R.choice([1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]) / 100, 2)
        y = div / price * 100
        q = "A share priced at %s pays an annual dividend of %s. What is the dividend yield, to one decimal place?" % (money(price), money(div))
        a = "%.1f%%" % y
        ws = ["%.1f%%" % (price / div), "%.1f%%" % (div / price), "%.1f%%" % (y * 10), "%.1f%%" % (y / 2)]
        e = "Dividend yield = dividend ÷ share price × 100%% = %s ÷ %s × 100%% ≈ %s." % (money(div), money(price), a)
    else:
        n = R.choice(range(200, 5001, 100))
        b = R.choice([9.95, 14.95, 19.95, 29.95])
        q = "%s buys %s shares at %s each and pays brokerage of %s. What is the total cost?" % (R.choice(NAMES), grp(n), money(price), money(b))
        a = money(n * price + b)
        ws = [money(n * price), money(n * price - b), money(n * (price + b)), money(n * price + b * 2)]
        e = "Total cost = %s × %s + %s = %s." % (grp(n), money(price), money(b), a)
    return it(q, a, ws, e, R)


def fin_inflation(R, lv):
    P = R.choice(range(2, 800)) + R.choice([0, 0.5, 0.25, 0.95])
    r = R.choice([2, 2.5, 3, 3.5, 4, 5, 6])
    n = R.choice([2, 3, 4, 5, 8, 10])
    item = R.choice(["a loaf of bread", "a pair of runners", "a bike", "a laptop", "a school bag", "a concert ticket", "a phone", "a tank of fuel"])
    FV = P * (1 + r / 100) ** n
    q = "%s costs %s today. If inflation averages %s p.a., what will it cost in %d years? (Answer to the nearest cent.)" % (item[0].upper() + item[1:], money(P), pct(r), n)
    a = money(FV)
    ws = [money(P * (1 + r / 100 * n)), money(P * (1 - r / 100) ** n), money(P * (1 + r / 100) ** (n - 1)), money(P * r / 100 * n)]
    e = "Inflation compounds like interest: FV = %s × (1 + %s)^%d = %s." % (money(P), str(r / 100), n, a)
    return it(q, a, ws, e, R)


def fin_ap_gp(R, lv):
    """sequences in finance: salary rises, savings plans (Advanced)"""
    nm = R.choice(NAMES)
    if R.random() < 0.5:
        a0 = R.choice(range(45000, 95001, 1000))
        d = R.choice(range(1000, 4001, 250))
        n = R.choice(range(5, 16))
        S = n * (2 * a0 + (n - 1) * d) / 2
        q = "%s earns %s in the first year, and the salary rises by %s each year. What are the total earnings over %d years?" % (nm, money(a0), money(d), n)
        a = money(S)
        ws = [money(a0 + (n - 1) * d), money(n * a0), money(n * (2 * a0 + n * d) / 2), money(n * (a0 + (n - 1) * d))]
        e = "An arithmetic series: Sₙ = n(2a + (n − 1)d) ÷ 2 = %d(2 × %s + %d × %s) ÷ 2 = %s." % (n, money(a0), n - 1, money(d), a)
    else:
        a0 = R.choice(range(40000, 90001, 1000))
        r = R.choice([2, 2.5, 3, 3.5, 4, 5])
        n = R.choice(range(4, 13))
        S = a0 * ((1 + r / 100) ** n - 1) / (r / 100)
        q = "%s earns %s in the first year, and the salary rises by %s each year. What are the total earnings over %d years? (Nearest dollar.)" % (nm, money(a0), pct(r), n)
        a = money(S, False)
        ws = [money(a0 * (1 + r / 100) ** (n - 1), False), money(a0 * n, False), money(a0 * (1 + r / 100) ** n, False), money(a0 * n * (1 + r / 100 * (n - 1) / 2) * 1.05, False)]
        e = "A geometric series with a = %s, r = %s: Sₙ = a(rⁿ − 1) ÷ (r − 1) = %s." % (money(a0), str(1 + r / 100), a)
    return it(q, a, ws, e, R)


FINANCE = [(1.0, fin_simple), (1.3, fin_compound), (0.8, fin_present), (1.1, fin_dep), (1.2, fin_annuity_fv), (1.2, fin_loan),
           (0.8, fin_annuity_pv), (0.8, fin_credit), (0.8, fin_shares), (0.7, fin_inflation), (0.9, fin_ap_gp)]


# ---------------------------------------------------------------- networks
LAYOUT = {5: [(160, 30), (285, 110), (240, 235), (80, 235), (35, 110)],
          6: [(100, 30), (230, 30), (300, 140), (230, 250), (100, 250), (30, 140)],
          7: [(160, 22), (275, 70), (305, 180), (225, 262), (95, 262), (15, 180), (45, 70)]}


def graph(R, n, extra):
    """a connected planar-ish weighted graph: the ring plus some chords that skip one vertex"""
    E = {}
    ring = [(i, (i + 1) % n) for i in range(n)]
    drop = R.randrange(n) if R.random() < 0.4 else None
    for k, e in enumerate(ring):
        if k != drop:
            E[tuple(sorted(e))] = R.randint(2, 15)
    chords = [(i, (i + 2) % n) for i in range(n)]
    R.shuffle(chords)
    used = set()
    for a, b in chords:
        if len(used) >= extra:
            break
        if a in used or b in used:
            continue
        E[tuple(sorted((a, b)))] = R.randint(3, 18)
        used.update((a, b))
    return E


def L(i):
    return "ABCDEFG"[i]


def svg(n, E):
    P = LAYOUT[n]
    s = ["<svg data-pf='lg' viewBox='0 0 320 285' width='320' height='285' role='img' aria-label='Weighted network'>"]
    for (a, b), w in sorted(E.items()):
        x1, y1 = P[a]
        x2, y2 = P[b]
        s.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='#555' stroke-width='2'/>" % (x1, y1, x2, y2))
    for (a, b), w in sorted(E.items()):
        x1, y1 = P[a]
        x2, y2 = P[b]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        s.append("<rect x='%.0f' y='%.0f' width='22' height='16' rx='3' fill='#fff'/>" % (mx - 11, my - 8))
        s.append("<text x='%.0f' y='%.0f' font-size='13' text-anchor='middle' fill='#c0392b'>%d</text>" % (mx, my + 5, w))
    for i, (x, y) in enumerate(P):
        s.append("<circle cx='%d' cy='%d' r='13' fill='#fff' stroke='#333' stroke-width='2'/>" % (x, y))
        s.append("<text x='%d' y='%d' font-size='14' font-weight='bold' text-anchor='middle'>%s</text>" % (x, y + 5, L(i)))
    s.append("</svg>")
    return "".join(s)


def adj(n, E):
    A = {i: [] for i in range(n)}
    for (a, b), w in E.items():
        A[a].append((b, w))
        A[b].append((a, w))
    return A


def dijkstra(n, E, s):
    A = adj(n, E)
    d = {s: 0}
    h = [(0, s)]
    while h:
        x, u = heapq.heappop(h)
        if x > d.get(u, 1e9):
            continue
        for v, w in A[u]:
            if x + w < d.get(v, 1e9):
                d[v] = x + w
                heapq.heappush(h, (x + w, v))
    return d


def all_paths(n, E, s, t):
    A = adj(n, E)
    out = []

    def go(u, seen, w):
        if u == t:
            out.append(w)
            return
        for v, ww in A[u]:
            if v not in seen:
                go(v, seen | {v}, w + ww)
    go(s, {s}, 0)
    return sorted(set(out))


def mst(n, E):
    par = list(range(n))

    def f(x):
        while par[x] != x:
            x = par[x]
        return x
    tot, k = 0, 0
    for (a, b), w in sorted(E.items(), key=lambda x: (x[1], x[0])):
        if f(a) != f(b):
            par[f(a)] = f(b)
            tot += w
            k += 1
    return tot


def net_basic(R, lv):
    n = R.choice([5, 6, 7])
    E = graph(R, n, R.randint(1, 3))
    deg = {i: 0 for i in range(n)}
    for a, b in E:
        deg[a] += 1
        deg[b] += 1
    pic = svg(n, E)
    k = R.randrange(4)
    if k == 0:
        v = R.randrange(n)
        q = pic + "What is the degree of vertex %s in this network?" % L(v)
        a = str(deg[v])
        ws = [str(deg[v] + 1), str(deg[v] - 1) if deg[v] > 1 else str(deg[v] + 2), str(sum(w for (x, y), w in E.items() if v in (x, y))), str(deg[v] + 2), str(len(E))]
        e = "The degree is the number of edges at the vertex. %s has %d edges." % (L(v), deg[v])
    elif k == 1:
        q = pic + "What is the sum of the degrees of all the vertices in this network?"
        a = str(2 * len(E))
        ws = [str(len(E)), str(2 * len(E) + 2), str(sum(E.values())), str(n), str(2 * len(E) - 1)]
        e = "Each edge adds 1 to the degree of both ends, so the sum of degrees = 2 × number of edges = 2 × %d = %s." % (len(E), a)
    elif k == 2:
        odd = sum(1 for v in deg.values() if v % 2)
        q = pic + "Which statement about this network is true?"
        opts = ["It has an Euler circuit", "It has an Euler trail but no Euler circuit", "It has neither an Euler trail nor an Euler circuit"]
        a = opts[0] if odd == 0 else opts[1] if odd == 2 else opts[2]
        ws = [o for o in opts if o != a] + ["It is not connected", "It is a tree"]
        e = "There are %d vertices of odd degree. 0 odd vertices: Euler circuit; exactly 2: Euler trail only; more than 2: neither." % odd
    else:
        q = pic + "A spanning tree of this network is drawn. How many edges does the spanning tree have?"
        a = str(n - 1)
        ws = [str(n), str(len(E)), str(len(E) - 1), str(n - 2), str(n + 1)]
        e = "A spanning tree joins all %d vertices with no cycles, so it has n − 1 = %d edges." % (n, n - 1)
    return it(q, a, ws, e, R)


def net_path(R, lv):
    n = R.choice([5, 6, 7])
    E = graph(R, n, R.randint(2, 3))
    s, t = R.sample(range(n), 2)
    d = dijkstra(n, E, s)
    ps = all_paths(n, E, s, t)
    if len(ps) < 3:
        return None
    a = d[t]
    direct = E.get(tuple(sorted((s, t))))
    ws = [str(x) for x in ps[1:4]] + [str(a + 1), str(sum(E.values()) // 2)]
    if direct and direct != a:
        ws.insert(0, str(direct))
    q = svg(n, E) + "The numbers are travel times in minutes. What is the shortest time to travel from %s to %s?" % (L(s), L(t))
    e = "Use Dijkstra’s algorithm: the shortest path from %s to %s takes %d minutes. Other routes take %s minutes." % (L(s), L(t), a, ", ".join(str(x) for x in ps[1:4]))
    return it(q, str(a) + " minutes", [w + " minutes" for w in ws], e, R)


def net_mst(R, lv):
    n = R.choice([5, 6, 7])
    E = graph(R, n, R.randint(2, 3))
    m = mst(n, E)
    small = sum(sorted(E.values())[:n - 1])
    ws = [str(sum(E.values())), str(m + R.randint(1, 3)), str(small) if small != m else str(m - 1), str(m + R.choice([4, 5, 6]))]
    q = svg(n, E) + "The numbers are costs (in $1000s) of laying cable. What is the total cost of the minimum spanning tree?"
    e = "Kruskal’s algorithm: take the cheapest edges one by one, skipping any that makes a cycle, until all %d vertices are joined (%d edges). Total = %d. Simply adding the %d smallest weights can make a cycle." % (n, n - 1, m, n - 1)
    return it(q, money(m * 1000), [money(int(w) * 1000) for w in ws], e, R)


def project(R):
    """activities with durations and immediate predecessors; returns acts, dur, pre"""
    n = R.randint(6, 8)
    acts = "ABCDEFGH"[:n]
    dur = {x: R.randint(2, 12) for x in acts}
    pre = {}
    for i, x in enumerate(acts):
        if i < 2:
            pre[x] = []
        else:
            k = R.choice([1, 1, 2])
            pre[x] = sorted(R.sample(acts[:i], min(k, i)))
    return acts, dur, pre


def cpa(acts, dur, pre):
    ES, EF = {}, {}
    for x in acts:
        ES[x] = max([EF[p] for p in pre[x]], default=0)
        EF[x] = ES[x] + dur[x]
    T = max(EF.values())
    succ = {x: [y for y in acts if x in pre[y]] for x in acts}
    LF, LS = {}, {}
    for x in reversed(acts):
        LF[x] = min([LS[s] for s in succ[x]], default=T)
        LS[x] = LF[x] - dur[x]
    return ES, EF, LS, LF, T


def table(acts, dur, pre):
    rows = "".join("<tr><td>%s</td><td>%d</td><td>%s</td></tr>" % (x, dur[x], ", ".join(pre[x]) or "–") for x in acts)
    return "<table class='sn-table'><tr><th>Activity</th><th>Duration (days)</th><th>Immediate predecessors</th></tr>%s</table>" % rows


def net_cpa(R, lv):
    acts, dur, pre = project(R)
    ES, EF, LS, LF, T = cpa(acts, dur, pre)
    tab = table(acts, dur, pre)
    k = R.randrange(3)
    if k == 0:
        q = "The table shows the activities in a project. What is the minimum time to complete the project?" + tab
        a = "%d days" % T
        ends = sorted({EF[x] for x in acts if EF[x] != T}, reverse=True)
        ws = ["%d days" % sum(dur.values())] + ["%d days" % x for x in ends[:2]] + ["%d days" % (T + R.randint(1, 4))]
        e = "Work forward: each activity starts when all its predecessors finish (earliest start). The latest earliest finish time is %d days." % T
    elif k == 1:
        fl = {x: LS[x] - ES[x] for x in acts}
        cand = [x for x in acts if fl[x] > 0]
        if not cand:
            return None
        x = R.choice(cand)
        q = "The table shows the activities in a project. What is the float time of activity %s?" % x + tab
        a = "%d days" % fl[x]
        ws = ["0 days", "%d days" % ES[x], "%d days" % LS[x], "%d days" % (fl[x] + dur[x]), "%d days" % (fl[x] + 1)]
        e = "Float = latest start − earliest start = %d − %d = %d days." % (LS[x], ES[x], fl[x])
    else:
        crit = [x for x in acts if LS[x] == ES[x]]
        a = ", ".join(crit)
        others = [x for x in acts if x not in crit]
        if not others:
            return None
        ws = []
        for _ in range(12):
            c = sorted(set(R.sample(acts, len(crit))))
            if c != crit:
                ws.append(", ".join(c))
        ws.append(", ".join(sorted(set(crit[:-1] + [R.choice(others)]))))
        q = "The table shows the activities in a project. Which activities are on the critical path?" + tab
        e = "Critical activities have zero float (earliest start = latest start). They are %s, and the project takes %d days." % (a, T)
    return it(q, a, ws, e, R)


NETWORKS = [(1.0, net_basic), (1.2, net_path), (1.0, net_mst), (1.4, net_cpa)]

MAKERS = {"finance": FINANCE, "networks": NETWORKS}


# ---------------------------------------------------------------- trigonometric identities (Extension 1)
from fractions import Fraction as Fr


def fr(x):
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator).replace("-", "−")
    s = "−" if x < 0 else ""
    return s + "<span class='fr'><span class='fn'>%d</span><span class='fd'>%d</span></span>" % (abs(x.numerator), x.denominator)


TRIPLES = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41), (12, 35, 37), (11, 60, 61)]
QS = {1: (1, 1), 2: (1, -1), 3: (-1, -1), 4: (-1, 1)}
QW = {1: "first", 2: "second", 3: "third", 4: "fourth"}


def tr_double(R, lv):
    a, b, c = R.choice(TRIPLES)
    if R.random() < 0.5:
        a, b = b, a
    q = R.choice([1, 2, 3, 4])
    ss, cs = QS[q]
    s, co = Fr(ss * a, c), Fr(cs * b, c)
    given = R.choice(["sin", "cos", "tan"])
    gv = {"sin": s, "cos": co, "tan": s / co}[given]
    ask = R.choice(["sin 2θ", "cos 2θ", "tan 2θ"])
    v = {"sin 2θ": 2 * s * co, "cos 2θ": co * co - s * s, "tan 2θ": 2 * (s / co) / (1 - (s / co) ** 2)}[ask]
    wr = {"sin 2θ": [2 * s, -2 * s * co, s * co, co * co - s * s], "cos 2θ": [s * s - co * co, 2 * co, 1 - s * s, 2 * s * co],
          "tan 2θ": [2 * s / co, -v, (s / co) ** 2, 2 * s * co]}[ask]
    qq = "If %s θ = %s and θ is in the %s quadrant, find the exact value of %s." % (given, fr(gv), QW[q], ask)
    e = ("Draw the triangle with sides %d, %d, %d: sin θ = %s and cos θ = %s in the %s quadrant. "
         "Use sin 2θ = 2 sin θ cos θ, cos 2θ = cos²θ − sin²θ and tan 2θ = 2 tan θ ÷ (1 − tan²θ), so %s = %s.") % (a, b, c, fr(s), fr(co), QW[q], ask, fr(v))
    return it(qq, fr(v), [fr(w) for w in wr if w != v], e, R)


EXACT = {15: ("(√6 − √2) ÷ 4", "(√6 + √2) ÷ 4", "2 − √3"), 75: ("(√6 + √2) ÷ 4", "(√6 − √2) ÷ 4", "2 + √3")}


def tr_compound(R, lv):
    base = R.choice([15, 75])
    k = R.choice([0, 1, 2, 3])
    ang = base + 90 * k if R.random() < 0.6 else 180 * R.choice([0, 1]) + (base if k % 2 == 0 else -base) % 360
    ang %= 360
    f = R.choice(["sin", "cos", "tan"])
    v = {"sin": math.sin, "cos": math.cos, "tan": math.tan}[f](math.radians(ang))
    vals = {"(√6 − √2) ÷ 4": (math.sqrt(6) - math.sqrt(2)) / 4, "(√6 + √2) ÷ 4": (math.sqrt(6) + math.sqrt(2)) / 4, "2 − √3": 2 - math.sqrt(3), "2 + √3": 2 + math.sqrt(3)}
    ans = None
    for k2, x in vals.items():
        for sg in (1, -1):
            if abs(sg * x - v) < 1e-9:
                ans = ("−" if sg < 0 else "") + ("(" + k2 + ")" if sg < 0 and k2.startswith("2") else k2)
    if ans is None:
        return None
    pool = [("−" if sg < 0 else "") + ("(" + k2 + ")" if sg < 0 and k2.startswith("2") else k2) for k2 in vals for sg in (1, -1)]
    split = {15: "45° − 30°", 75: "45° + 30°"}
    rad = R.random() < 0.4
    an = ("%dπ/12" % (ang // 15) if ang // 15 != 1 else "π/12") if rad else "%d°" % ang
    q = "Find the exact value of %s %s." % (f, an)
    e = "Use the compound angle formulas with %s and the exact values of 30°, 45° and 60°, and the sign of %s in the quadrant of %d°. %s %s = %s." % (
        split[base], f, ang, f, an, ans)
    return it(q, ans, [p for p in pool if p != ans], e, R)


def tr_aux(R, lv):
    a, b = R.randint(2, 12), R.randint(2, 12)
    if a == b:
        return None
    Rr = math.hypot(a, b)
    al = math.degrees(math.atan2(b, a))
    rs = ("%d" % Rr) if abs(Rr - round(Rr)) < 1e-9 else "√%d" % (a * a + b * b)
    form = R.choice(["sin", "cos"])
    if form == "sin":
        q = "Write %d sin x + %d cos x in the form R sin(x + α), with R > 0 and 0° < α < 90°. (α to 1 decimal place.)" % (a, b)
        ans = "%s sin(x + %.1f°)" % (rs, al)
        ws = ["%s sin(x + %.1f°)" % (rs, 90 - al), "%d sin(x + %.1f°)" % (a + b, al), "%s sin(x − %.1f°)" % (rs, al), "%s sin(x + %.1f°)" % ("√%d" % (a + b) if a + b not in (1, 4, 9, 16, 25) else str(a + b), al)]
        e = "R = √(%d² + %d²) = %s and tan α = %d ÷ %d, so α ≈ %.1f°." % (a, b, rs, b, a, al)
    else:
        q = "Write %d cos x + %d sin x in the form R cos(x − α), with R > 0 and 0° < α < 90°. (α to 1 decimal place.)" % (a, b)
        ans = "%s cos(x − %.1f°)" % (rs, al)
        ws = ["%s cos(x − %.1f°)" % (rs, 90 - al), "%s cos(x + %.1f°)" % (rs, al), "%d cos(x − %.1f°)" % (a + b, al), "%s cos(x − %.1f°)" % (rs, math.degrees(math.atan2(a, b)) + 1)]
        e = "R cos(x − α) = R cos x cos α + R sin x sin α, so R cos α = %d and R sin α = %d: R = %s and tan α = %d ÷ %d, α ≈ %.1f°." % (a, b, rs, b, a, al)
    return it(q, ans, ws, e, R)


GEN = [("sin", "1/2", "π/6"), ("sin", "√3/2", "π/3"), ("sin", "1/√2", "π/4"), ("cos", "1/2", "π/3"), ("cos", "√3/2", "π/6"), ("cos", "1/√2", "π/4"),
       ("tan", "1", "π/4"), ("tan", "√3", "π/3"), ("tan", "1/√3", "π/6")]


def gsol(f, a):
    if f == "sin":
        return "x = nπ + (−1)ⁿ%s" % a
    if f == "cos":
        return "x = 2nπ ± %s" % a
    return "x = nπ + %s" % a


def tr_general(R, lv):
    f, v, a = R.choice(GEN)
    neg = R.random() < 0.35
    if neg:
        v = "−" + v
        a = {"sin": "(−" + a + ")", "cos": "(π − " + a + ")", "tan": "(−" + a + ")"}[f]
        a = a.replace("(π − π/3)", "2π/3").replace("(π − π/6)", "5π/6").replace("(π − π/4)", "3π/4")
        if f == "tan":
            a = a.strip("()")
    ans = gsol(f, a)
    others = [gsol(g, a) for g in ("sin", "cos", "tan") if g != f] + ["x = 2nπ + " + a, "x = nπ ± " + a]
    q = "Find the general solution of %s x = %s, where n is an integer." % (f, v)
    e = "The basic angle gives %s; then %s." % (a, {"sin": "sin x = sin α has x = nπ + (−1)ⁿα", "cos": "cos x = cos α has x = 2nπ ± α", "tan": "tan x = tan α has x = nπ + α"}[f])
    return it(q, ans, others, e, R)


def tr_tform(R, lv):
    p, q0 = R.randint(1, 7), R.randint(1, 7)
    if math.gcd(p, q0) != 1 or p == q0:
        return None
    t = Fr(p, q0) * (R.choice([1, -1]) if lv > 0.5 else 1)
    f = R.choice(["sin θ", "cos θ", "tan θ"])
    v = {"sin θ": 2 * t / (1 + t * t), "cos θ": (1 - t * t) / (1 + t * t), "tan θ": 2 * t / (1 - t * t) if t * t != 1 else None}[f]
    if v is None:
        return None
    ws = [2 * t / (1 - t * t) if t * t != 1 else 2 * t, (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t), 2 * t, t / (1 + t * t), (1 + t * t) / (1 - t * t) if t * t != 1 else 3 * t]
    qq = "If t = tan(θ/2) = %s, find the exact value of %s." % (fr(t), f)
    e = "The t-formulas: sin θ = 2t ÷ (1 + t²), cos θ = (1 − t²) ÷ (1 + t²), tan θ = 2t ÷ (1 − t²). Here %s = %s." % (f, fr(v))
    return it(qq, fr(v), [fr(w) for w in ws if w != v], e, R)


def tr_quad(R, lv):
    """solve a quadratic in sin or cos on [0, 2π]"""
    f = R.choice(["sin", "cos"])
    roots = R.choice([(Fr(1, 2), Fr(-1)), (Fr(1), Fr(-1, 2)), (Fr(1, 2), Fr(1)), (Fr(-1, 2), Fr(0)), (Fr(1, 2), Fr(0)), (Fr(1), Fr(0)), (Fr(-1), Fr(1, 2))])
    r1, r2 = roots
    A, B, C = 2, -2 * (r1 + r2), 2 * r1 * r2
    den = Fr(1)
    for x in (B, C):
        den = den * x.denominator // math.gcd(den, x.denominator) if x.denominator != 1 else den
    A, B, C = A * den, B * den, C * den
    sols = set()
    table = {"sin": {Fr(1, 2): ["π/6", "5π/6"], Fr(-1, 2): ["7π/6", "11π/6"], Fr(1): ["π/2"], Fr(-1): ["3π/2"], Fr(0): ["0", "π", "2π"]},
             "cos": {Fr(1, 2): ["π/3", "5π/3"], Fr(-1, 2): ["2π/3", "4π/3"], Fr(1): ["0", "2π"], Fr(-1): ["π"], Fr(0): ["π/2", "3π/2"]}}
    order = ["0", "π/6", "π/3", "π/2", "2π/3", "5π/6", "π", "7π/6", "4π/3", "3π/2", "5π/3", "11π/6", "2π"]
    for r in roots:
        sols.update(table[f][r])
    ans = ", ".join(x for x in order if x in sols)

    def term(c, s, first=False):
        c = int(c)
        if c == 0:
            return ""
        sg = "−" if c < 0 else ("" if first else "+")
        n = "" if abs(c) == 1 and s else str(abs(c))
        return ("%s%s%s" % (sg, n, s)) if first else (" %s %s%s" % (sg, n, s))
    eq = term(A, "%s²x" % f, True) + term(B, "%s x" % f) + term(C, "") + " = 0"
    other = "cos" if f == "sin" else "sin"
    wrs = []
    for r in roots:
        wrs.append(", ".join(x for x in order if x in table[f][r]))
    for r in roots:
        wrs.append(", ".join(x for x in order if x in set().union(*[table[other][z] for z in roots if z in table[other]])))
    q = "Solve %s for 0 ≤ x ≤ 2π." % eq
    e = "Factorise as a quadratic in %s x: %s x = %s or %s x = %s. Then list every solution in [0, 2π]: %s." % (f, f, fr(r1), f, fr(r2), ans)
    return it(q, ans, [w for w in wrs if w], e, R)


TRIGID = [(1.4, tr_double), (0.7, tr_compound), (1.0, tr_aux), (0.6, tr_general), (0.8, tr_tform), (0.6, tr_quad)]
MAKERS["trigid"] = TRIGID
