# -*- coding: utf-8 -*-
"""Own makers for AP Macroeconomics and AP Microeconomics (us_ap.py). maker(R, lv) -> item or None."""
import math
from fractions import Fraction as F
from us_ap_own import item, num, fr

GOODS = ["coffee", "smartphones", "sneakers", "pizza", "gasoline", "concert tickets", "laptops", "bicycles", "wheat", "orange juice",
         "movie tickets", "textbooks", "electric cars", "milk", "video games", "haircuts", "hotel rooms", "airline tickets", "lumber", "solar panels",
         "headphones", "ice cream", "umbrellas", "running shoes", "corn", "apartments", "bottled water", "tablets", "furniture", "sugar"]
PAIRS = [("wheat", "cloth"), ("cars", "computers"), ("corn", "steel"), ("wine", "cheese"), ("rice", "textiles"), ("fish", "lumber"),
         ("tractors", "shirts"), ("coffee", "tea"), ("phones", "shoes"), ("chairs", "tables")]
COUNTRIES = ["Alpha", "Beta", "Gamma", "Delta", "Atlantis", "Freedonia", "Westland", "Eastland", "Northland", "Southland"]


def M(x, d=0):
    """money: $1,234 or $12.50"""
    neg = x < 0
    x = abs(x)
    if d == 0 and abs(x - round(x)) < 1e-9:
        s = "${:,}".format(int(round(x)))
    else:
        s = "${:,.2f}".format(x)
    return ("−" if neg else "") + s


def B(x):
    """billions"""
    return M(x) + " billion"


def shuf(R, w):
    w = list(w)
    R.shuffle(w)
    return w


def mitem(q, ans, wrongs, e, R=None):
    ws = []
    for w in wrongs:
        if w and w != ans and w not in ws:
            ws.append(w)
    return item(q, ans, ws, e)


def nm(q, v, wrongs, fmt, e):
    a = fmt(v)
    ws = []
    for w in list(wrongs) + [v * 2, v / 2, v + 1, v * 10]:
        if w is None:
            continue
        s = fmt(w)
        if s != a and s not in ws and not s.startswith("−"):
            ws.append(s)
    return item(q, a, ws, e)


def pct(x):
    return num(x) + "%"


def rows_maker(rows, qfmt="{0}", back=None):
    """rows: [(key, value)] → ask key→value (and value→key if back)"""
    def mk(R, lv):
        i = R.randrange(len(rows))
        k, v = rows[i][:2]
        if back and R.random() < .5:
            w = shuf(R, [r[0] for j, r in enumerate(rows) if r[1] != v])
            return item(back.format(v), k, w, "%s: %s." % (k[0].upper() + k[1:], v))
        w = shuf(R, [r[1] for j, r in enumerate(rows) if r[1] != v])
        return item(qfmt.format(k), v, w, "%s: %s." % (k[0].upper() + k[1:], v))
    return mk


def bank(rows):
    def mk(R, lv):
        q, a, w, e = R.choice(rows)
        return item(q, a, shuf(R, w), e)
    return mk


# ====================================================================== shared: basic concepts
def opp_cost(R, lv):
    a, b = R.choice(PAIRS)
    c = R.choice(COUNTRIES)
    xa, xb = R.choice([(10, 20), (20, 40), (30, 10), (40, 20), (12, 36), (50, 25), (16, 8), (60, 30), (24, 72), (100, 50), (18, 54), (45, 15)])
    k = R.randrange(3)
    if k == 0:
        v = F(xb, xa)
        return mitem("%s can produce either %d units of %s or %d units of %s with its resources. What is the opportunity cost of 1 unit of %s?" % (c, xa, a, xb, b, a),
                     "%s units of %s" % (fr(v), b), ["%s units of %s" % (fr(1 / v), b), "%s units of %s" % (fr(v), a), "%d units of %s" % (xb, b)],
                     "Giving up %d %s for %d %s means each unit of %s costs %d/%d = %s units of %s." % (xb, b, xa, a, a, xb, xa, fr(v), b))
    if k == 1:
        v = F(xa, xb)
        return mitem("%s can produce either %d units of %s or %d units of %s. What is the opportunity cost of 1 unit of %s?" % (c, xa, a, xb, b, b),
                     "%s units of %s" % (fr(v), a), ["%s units of %s" % (fr(1 / v), a), "%s units of %s" % (fr(v), b), "%d units of %s" % (xa, a)],
                     "Each unit of %s costs %d/%d = %s units of %s." % (b, xa, xb, fr(v), a))
    c2 = R.choice([x for x in COUNTRIES if x != c])
    ya, yb = R.choice([(20, 10), (15, 45), (40, 10), (8, 24), (30, 90), (25, 50), (60, 20)])
    if F(xb, xa) == F(yb, ya):
        return None
    ca = c if F(xb, xa) < F(yb, ya) else c2
    other = c2 if ca == c else c
    return mitem("With the same resources, %s can make %d %s or %d %s, and %s can make %d %s or %d %s. Which country has the comparative advantage in %s?" % (c, xa, a, xb, b, c2, ya, a, yb, b, a),
                 ca, [other, "Neither country", "Both countries equally"],
                 "Opportunity cost of 1 %s: %s gives up %s %s, %s gives up %s %s. The lower opportunity cost (%s) has the comparative advantage." % (a, c, fr(F(xb, xa)), b, c2, fr(F(yb, ya)), b, ca))


PPC_ROWS = [("A point inside the production possibilities curve", "shows inefficient use of resources, such as unemployment"),
            ("A point on the production possibilities curve", "shows an efficient use of all resources"),
            ("A point outside the production possibilities curve", "is unattainable with current resources and technology"),
            ("A bowed-out (concave) production possibilities curve", "shows increasing opportunity costs"),
            ("A straight-line production possibilities curve", "shows constant opportunity costs"),
            ("An outward shift of the production possibilities curve", "shows economic growth"),
            ("A movement along the production possibilities curve", "shows the opportunity cost of producing more of one good"),
            ("An inward shift of the production possibilities curve", "shows a loss of resources, such as after a natural disaster")]
PPC_SHIFT = [("an increase in the labor force", "shifts outward"), ("new technology in all industries", "shifts outward"), ("a natural disaster that destroys factories", "shifts inward"),
             ("a rise in unemployment", "does not shift; the economy moves to a point inside the curve"), ("more investment in capital goods", "shifts outward over time"),
             ("better education and training", "shifts outward"), ("a war that destroys capital", "shifts inward"),
             ("full employment returning after a recession", "does not shift; the economy moves from inside the curve to the curve"),
             ("discovery of new natural resources", "shifts outward"), ("an aging population that shrinks the labor force", "shifts inward")]


def ppc(R, lv):
    if R.random() < .5:
        return rows_maker(PPC_ROWS, "{0}", "Which of these {0}?")(R, lv) if False else rows_maker(PPC_ROWS, "What does this show? {0}")(R, lv)
    k, v = R.choice(PPC_SHIFT)
    w = shuf(R, sorted({r[1] for r in PPC_SHIFT if r[1] != v}))
    return item("How does the production possibilities curve respond to %s?" % k, "It " + v, ["It " + x for x in w], "Only a change in resources or technology shifts the curve; idle resources move the economy inside it.")


# demand / supply determinants
DEM = [("consumers’ incomes rise and the good is normal", "D", +1), ("consumers’ incomes rise and the good is inferior", "D", -1),
       ("the price of a substitute rises", "D", +1), ("the price of a complement rises", "D", -1), ("tastes shift toward the good", "D", +1),
       ("the number of buyers increases", "D", +1), ("buyers expect the price to rise next month", "D", +1), ("the price of a substitute falls", "D", -1),
       ("the price of a complement falls", "D", +1), ("a health report says the good is harmful", "D", -1)]
SUP = [("the cost of an input rises", "S", -1), ("a new technology lowers production costs", "S", +1), ("the government gives producers a subsidy", "S", +1),
       ("the government places a per-unit tax on producers", "S", -1), ("more firms enter the market", "S", +1), ("bad weather destroys part of the crop", "S", -1),
       ("wages in the industry fall", "S", +1), ("producers expect higher prices next month and hold back output", "S", -1)]


def sd_shift(R, lv):
    g = R.choice(GOODS)
    k = R.randrange(3)
    if k < 2:
        ev, curve, d = R.choice(DEM + SUP)
        if curve == "D":
            P = "rises" if d > 0 else "falls"
            Q = "rises" if d > 0 else "falls"
        else:
            P = "falls" if d > 0 else "rises"
            Q = "rises" if d > 0 else "falls"
        ans = "Price %s and quantity %s" % (P, Q)
        opts = ["Price rises and quantity rises", "Price rises and quantity falls", "Price falls and quantity rises", "Price falls and quantity falls"]
        if k == 0:
            return item("In the market for %s, %s. What happens to the equilibrium price and quantity?" % (g, ev), ans, shuf(R, [o for o in opts if o != ans]),
                        "This %s %s, so price %s and quantity %s." % ("shifts demand" if curve == "D" else "shifts supply", "right" if d > 0 else "left", P, Q))
        ans = "%s shifts %s" % ("Demand" if curve == "D" else "Supply", "right" if d > 0 else "left")
        opts = ["Demand shifts right", "Demand shifts left", "Supply shifts right", "Supply shifts left"]
        return item("In the market for %s, %s. Which curve shifts, and which way?" % (g, ev), ans, shuf(R, [o for o in opts if o != ans]),
                    "A change in a non-price determinant of %s shifts the %s curve %s." % ("demand" if curve == "D" else "supply", "demand" if curve == "D" else "supply", "right" if d > 0 else "left"))
    # double shift
    d1 = R.choice([1, -1])
    s1 = R.choice([1, -1])
    if d1 == s1:
        ans = "Quantity %s; the change in price is indeterminate" % ("rises" if d1 > 0 else "falls")
    else:
        ans = "Price %s; the change in quantity is indeterminate" % ("rises" if d1 > 0 else "falls")
    opts = ["Quantity rises; the change in price is indeterminate", "Quantity falls; the change in price is indeterminate",
            "Price rises; the change in quantity is indeterminate", "Price falls; the change in quantity is indeterminate"]
    return item("In the market for %s, demand %s and supply %s at the same time. What can be said for certain?" % (g, "increases" if d1 > 0 else "decreases", "increases" if s1 > 0 else "decreases"),
                ans, shuf(R, [o for o in opts if o != ans]), "When both curves shift, one variable is certain and the other depends on the sizes of the shifts.")


def sd_price(R, lv):
    g = R.choice(GOODS)
    a, b = R.choice([(100, 2), (120, 4), (80, 2), (200, 5), (60, 1), (150, 3), (90, 3), (240, 6)])
    c, d = R.choice([(10, 2), (0, 4), (20, 3), (-20, 4), (5, 1), (0, 2), (-30, 6)])
    Pe = F(a - c, b + d)
    if Pe <= 0 or Pe.denominator != 1:
        return None
    Qe = a - b * Pe
    if Qe <= 0:
        return None
    k = R.randrange(3)
    de = "Q<sub>d</sub> = %d − %dP" % (a, b) if b != 1 else "Q<sub>d</sub> = %d − P" % a
    se = "Q<sub>s</sub> = %s%dP" % ("%d + " % c if c > 0 else "−%d + " % -c if c < 0 else "", d) if d != 1 else "Q<sub>s</sub> = %s P" % ("%d +" % c if c else "")
    if k == 0:
        return nm("In the market for %s, %s and %s. What is the equilibrium price?" % (g, de, se), int(Pe), [int(Qe), int(Pe) + 2, abs(a - c)], M,
                  "Set Q<sub>d</sub> = Q<sub>s</sub>: %d − %dP = %d + %dP, so P = %s." % (a, b, c, d, M(int(Pe))))
    if k == 1:
        return nm("In the market for %s, %s and %s. What is the equilibrium quantity?" % (g, de, se), int(Qe), [int(Pe), int(Qe) + b, a], lambda x: "{:,}".format(int(x)) if x == int(x) else num(x),
                  "Equilibrium price is %s, so Q = %d − %d(%d) = %d." % (M(int(Pe)), a, b, int(Pe), int(Qe)))
    P = int(Pe) + R.choice([-4, -3, -2, 2, 3, 4])
    if P <= 0:
        return None
    qd, qs = a - b * P, c + d * P
    if qd < 0 or qs < 0:
        return None
    if P > Pe:
        ans = "a surplus of %d units" % (qs - qd)
        w = ["a shortage of %d units" % (qs - qd), "a surplus of %d units" % qs, "no surplus or shortage"]
    else:
        ans = "a shortage of %d units" % (qd - qs)
        w = ["a surplus of %d units" % (qd - qs), "a shortage of %d units" % qd, "no surplus or shortage"]
    return item("In the market for %s, %s and %s. If the price is %s, what results?" % (g, de, se, M(P)), ans, w,
                "At %s, Q<sub>d</sub> = %d and Q<sub>s</sub> = %d." % (M(P), qd, qs))


MARG = [
    ("Marginal analysis means", "comparing the additional benefit and the additional cost of one more unit", ["comparing the total benefit and the total cost of all units", "choosing the option with the lowest price", "adding up all past costs before deciding"]),
    ("Scarcity means that", "wants are unlimited but resources are limited", ["resources are unlimited but wants are limited", "prices are always rising", "only poor countries must make choices"]),
    ("Opportunity cost is", "the value of the next best alternative given up", ["the money price paid for a good", "the value of all alternatives given up", "the cost already paid that cannot be recovered"]),
    ("A sunk cost is", "a cost already paid that cannot be recovered", ["a cost that changes with output", "the value of the next best alternative", "a cost paid only in the long run"]),
    ("The factors of production are", "land, labor, capital and entrepreneurship", ["money, stocks, bonds and land", "labor, wages, rent and profit", "consumers, firms, banks and government"]),
    ("Capital, as a factor of production, means", "tools, machines and buildings used to produce goods", ["money that is saved in a bank account", "shares of stock owned by households", "natural resources such as land and water"]),
    ("Positive economics", "describes what is and can be tested with evidence", ["states what ought to be done", "is always about good news", "only studies government policy"]),
    ("Normative economics", "makes value judgments about what ought to be", ["describes facts that can be tested", "studies only individual firms", "measures output with statistics"]),
    ("Microeconomics studies", "the choices of individual households, firms and markets", ["the economy as a whole, such as inflation", "only government budgets", "only international trade"]),
    ("Macroeconomics studies", "the economy as a whole, such as output, unemployment and inflation", ["the choices of a single household or firm", "the price of one good in one market", "only the costs of one firm"]),
    ("The law of demand says that", "as price rises, quantity demanded falls, other things equal", ["as price rises, quantity demanded rises, other things equal", "as income rises, demand always rises", "as supply rises, demand rises"]),
    ("The law of supply says that", "as price rises, quantity supplied rises, other things equal", ["as price rises, quantity supplied falls, other things equal", "as demand rises, supply falls", "as costs rise, supply rises"]),
    ("A change in quantity demanded is caused by", "a change in the good’s own price", ["a change in consumers’ incomes", "a change in the price of a substitute", "a change in tastes"]),
    ("A change in demand is caused by", "a change in a non-price determinant such as income or tastes", ["a change in the good’s own price", "a change in the quantity supplied", "a movement along the demand curve"]),
    ("In a market economy, what to produce is decided mainly by", "the decisions of consumers and producers through prices", ["a central planning agency", "tradition passed down over generations", "the largest firm in each industry"]),
    ("In a command economy, what to produce is decided mainly by", "the government", ["consumers through prices", "tradition", "private firms competing for profit"]),
    ("Trade based on comparative advantage", "lets both partners consume outside their own production possibilities curves", ["helps only the country with the absolute advantage", "makes both countries produce inside their curves", "always lowers the output of both countries"]),
    ("Terms of trade are good for both countries when they lie", "between the two countries’ opportunity costs", ["above both countries’ opportunity costs", "below both countries’ opportunity costs", "exactly at one country’s opportunity cost"]),
    ("Absolute advantage means", "being able to produce more of a good with the same resources", ["producing a good at a lower opportunity cost", "exporting more than you import", "having more money than other countries"]),
    ("Comparative advantage means", "producing a good at a lower opportunity cost", ["producing more of a good with the same resources", "having the highest price for a good", "being the only country that makes a good"]),
]


def concepts(R, lv):
    q, a, w = R.choice(MARG)
    return item(q, a, shuf(R, w), "%s %s." % (q, a))


def utility(R, lv):
    g1, g2 = R.sample(["pizza", "tacos", "movies", "books", "songs", "coffee", "sandwiches", "games"], 2)
    p1, p2 = R.choice([(2, 4), (3, 6), (5, 10), (4, 2), (2, 1), (6, 3), (1, 2), (5, 5)])
    k = R.randrange(3)
    if k == 0:
        mu1 = R.choice([10, 12, 20, 24, 30, 40, 18])
        mu2 = R.choice([8, 16, 20, 36, 15, 60])
        r1, r2 = F(mu1, p1), F(mu2, p2)
        if r1 == r2:
            ans = "Neither; the consumer is already maximizing utility"
        else:
            ans = "Buy more %s" % (g1 if r1 > r2 else g2)
        return mitem("A consumer buys %s ($%d each) and %s ($%d each). The last %s gave %d utils and the last %s gave %d utils. What should the consumer do?" % (g1, p1, g2, p2, g1[:-1] if g1.endswith("s") else g1, mu1, g2[:-1] if g2.endswith("s") else g2, mu2),
                     ans, ["Buy more %s" % g1, "Buy more %s" % g2, "Neither; the consumer is already maximizing utility", "Spend all income on the cheaper good"],
                     "Compare marginal utility per dollar: %s/%d = %s and %s/%d = %s. Buy more of the good with the higher MU per dollar until they are equal." % (mu1, p1, fr(r1), mu2, p2, fr(r2)))
    if k == 1:
        tus = [0]
        mus = sorted(R.sample(range(4, 40), 4), reverse=True)
        for m in mus:
            tus.append(tus[-1] + m)
        n = R.randint(2, 4)
        return nm("Total utility from 1, 2, 3 and 4 %s is %s utils. What is the marginal utility of the %s one?" % (g1, ", ".join(map(str, tus[1:])), ["", "first", "second", "third", "fourth"][n]),
                  mus[n - 1], [tus[n], tus[n] / n, mus[n - 2] if n > 1 else mus[1]], lambda x: num(x) + " utils",
                  "MU = change in total utility = %d − %d = %d utils." % (tus[n], tus[n - 1], mus[n - 1]))
    return bank([
        ("The law of diminishing marginal utility says that", "each additional unit consumed adds less satisfaction than the one before",
         ["total utility falls as more is consumed", "prices fall as more is bought", "marginal utility is always negative"], "Total utility can still rise while marginal utility falls."),
        ("A consumer maximizes utility when", "the marginal utility per dollar is equal for every good bought", ["total utility is equal for every good", "the same amount is spent on every good", "marginal utility is zero for every good"],
         "MU<sub>x</sub>/P<sub>x</sub> = MU<sub>y</sub>/P<sub>y</sub> with all income spent."),
        ("When marginal utility is negative, total utility is", "falling", ["rising", "at its maximum", "zero"], "One more unit makes the consumer worse off."),
        ("When marginal utility is zero, total utility is", "at its maximum", ["zero", "falling", "rising quickly"], "Total utility stops rising."),
    ])(R, lv)


# ====================================================================== Macro: indicators
GDP_IN = [("a new car made in the United States and sold this year", "counted"), ("a used car sold this year", "not counted, because it was produced in an earlier year"),
          ("the purchase of shares of stock", "not counted, because it is a financial transaction"), ("a Social Security payment", "not counted, because it is a transfer payment"),
          ("a haircut bought from a barber", "counted"), ("steel bought by a car maker to build cars", "not counted separately, because it is an intermediate good"),
          ("a new house built this year", "counted"), ("unpaid housework", "not counted, because it is a nonmarket activity"),
          ("a car made by an American company in Mexico", "not counted in U.S. GDP, because it is produced outside the United States"),
          ("a car made by a Japanese company in Ohio", "counted in U.S. GDP, because it is produced in the United States"),
          ("a government purchase of a new fighter jet", "counted"), ("an unemployment benefit check", "not counted, because it is a transfer payment"),
          ("illegal drug sales", "not counted, because they are underground transactions"), ("goods produced this year but not yet sold", "counted as inventory investment")]


def gdp(R, lv):
    k = R.randrange(9)
    Cn = R.choice(COUNTRIES)
    if k == 0:
        C, I, G = R.choice([800, 1200, 2000, 3500, 14000, 600]), R.choice([200, 300, 500, 900, 3800, 150]), R.choice([250, 400, 600, 1000, 4100, 180])
        X, Mi = R.choice([(100, 150), (300, 200), (50, 80), (2500, 3200), (120, 60), (90, 140)])
        Y = C + I + G + X - Mi
        return nm("%s has consumption %s, investment %s, government purchases %s, exports %s and imports %s. What is GDP?" % (Cn, B(C), B(I), B(G), B(X), B(Mi)),
                  Y, [C + I + G + X + Mi, C + I + G, C + I + G + X], B, "GDP = C + I + G + (X − M) = %s." % B(Y))
    if k == 1:
        g, ans = R.choice(GDP_IN)
        opts = sorted({r[1] for r in GDP_IN if r[1] != ans})
        if ans == "counted":
            w = shuf(R, [o for o in opts if o.startswith("not")])
        else:
            w = ["counted"] + shuf(R, [o for o in opts if o != ans and o.startswith("not")])
        return item("Is %s counted in this year’s U.S. GDP?" % g, ans[0].upper() + ans[1:], [x[0].upper() + x[1:] for x in w],
                    "GDP counts the market value of final goods and services produced within a country in a year.")
    if k == 2:
        nom = R.choice([1100, 1200, 1500, 2000, 2400, 3000, 5000, 900])
        d = R.choice([100, 110, 120, 125, 150, 80, 200])
        real = nom * 100 / d
        return nm("In %s, nominal GDP is %s and the GDP deflator is %d. What is real GDP?" % (Cn, B(nom), d), real, [nom * d / 100, nom - d, nom / d], B,
                  "Real GDP = nominal GDP ÷ deflator × 100 = %s." % B(real))
    if k == 3:
        c1 = R.choice([100, 120, 150, 200, 250, 180])
        g = R.choice([2, 3, 4, 5, 6, 8, 10, 12.5, 20])
        c2 = c1 * (1 + g / 100)
        y1 = R.choice([2023, 2024, 2025, 2019, 2020])
        return nm("In %s, the CPI was %s in one year and %s the next year. What was the inflation rate?" % (Cn, num(c1), num(c2)), g, [c2 - c1, c2 / c1, g / 2], pct,
                  "Inflation = (%s − %s)/%s × 100 = %s%%." % (num(c2), num(c1), num(c1), num(g)))
    if k == 4:
        E = R.choice([90, 92, 94, 95, 96, 180, 380, 150])
        U = R.choice([4, 5, 6, 8, 10, 12, 20])
        rate = U / (U + E) * 100
        return nm("%s has %s million employed and %s million unemployed. What is the unemployment rate?" % (Cn, num(E), num(U)), rate, [U / E * 100, U, rate * 2], pct,
                  "Unemployment rate = unemployed ÷ labor force = %d ÷ (%s + %d) = %s%%." % (U, num(E), U, num(rate)))
    if k == 5:
        LF = R.choice([150, 160, 180, 120, 64])
        A = R.choice([200, 250, 240, 300, 100])
        if LF >= A:
            return None
        return nm("In %s, the adult population is %d million and the labor force is %d million. What is the labor force participation rate?" % (Cn, A, LF), LF / A * 100,
                  [A / LF * 100, (A - LF) / A * 100, LF / A * 50], pct, "LFPR = labor force ÷ adult population × 100 = %d/%d × 100." % (LF, A))
    if k == 6:
        i = R.choice([3, 4, 5, 6, 7, 8, 10])
        pi = R.choice([1, 2, 3, 4, 6])
        q = R.choice(["real interest rate", "nominal"])
        if q == "real interest rate":
            return nm("In %s, a loan has a nominal interest rate of %d%% and inflation is %d%%. What is the real interest rate?" % (Cn, i, pi), i - pi, [i + pi, i * pi, pi - i if pi > i else i / 2], pct,
                      "Real rate = nominal rate − inflation = %d − %d = %d%%." % (i, pi, i - pi))
        r = R.choice([1, 2, 3, 4])
        return nm("A lender in %s wants a real return of %d%% and expects %d%% inflation. What nominal rate should the lender charge?" % (Cn, r, pi), r + pi, [abs(r - pi) if r != pi else r * 3, r * pi, r], pct,
                  "Nominal rate = real rate + expected inflation = %d%%." % (r + pi))
    if k == 7:
        rows = [("a worker who quits to look for a better job in the same field", "frictional"), ("a recent graduate searching for a first job", "frictional"),
                ("a factory worker replaced by robots", "structural"), ("a coal miner whose skills are no longer in demand", "structural"),
                ("a construction worker laid off during a recession", "cyclical"), ("a retail worker laid off when spending falls in a downturn", "cyclical"),
                ("a ski instructor out of work in summer", "seasonal"), ("a typesetter whose job disappeared with digital printing", "structural"),
                ("a nurse moving to a new city and looking for work", "frictional"), ("an auto worker laid off because car sales fall in a recession", "cyclical")]
        g, ans = R.choice(rows)
        return item("What type of unemployment describes %s?" % g, ans + " unemployment",
                    [x + " unemployment" for x in shuf(R, [t for t in ["frictional", "structural", "cyclical", "seasonal"] if t != ans])],
                    "Frictional = between jobs; structural = skills mismatch; cyclical = caused by a recession.")
    return bank([
        ("The natural rate of unemployment equals", "frictional plus structural unemployment", ["cyclical unemployment", "zero unemployment", "frictional plus cyclical unemployment"],
         "At full employment there is no cyclical unemployment."),
        ("Unexpected inflation hurts", "lenders who receive a fixed interest rate", ["borrowers with fixed-rate loans", "people with variable-rate savings", "the government as a borrower"],
         "They are repaid in dollars that buy less."),
        ("Unexpected inflation helps", "borrowers with fixed-rate loans", ["lenders with fixed-rate loans", "people on fixed incomes", "savers holding cash"], "They repay with cheaper dollars."),
        ("A discouraged worker is", "not counted in the labor force", ["counted as unemployed", "counted as employed", "counted twice"], "They have stopped looking for work."),
        ("The CPI tends to overstate the cost of living partly because of", "substitution bias", ["transfer payments", "net exports", "the GDP deflator"],
         "Consumers switch to cheaper goods, but the fixed basket does not."),
        ("A recession is usually defined as", "a significant decline in real GDP lasting more than a few months", ["any rise in prices", "a fall in nominal GDP for one month", "a rise in the stock market"],
         "It is the contraction phase of the business cycle."),
        ("The phases of the business cycle are", "expansion, peak, contraction and trough", ["inflation, deflation, stagflation and growth", "saving, investing, spending and lending", "supply, demand, equilibrium and surplus"],
         "Real GDP rises in an expansion and falls in a contraction."),
        ("The GDP deflator differs from the CPI because it", "includes all final goods and services produced domestically", ["includes only consumer goods", "includes imported goods", "uses a fixed basket"],
         "The CPI uses a fixed basket of goods bought by consumers."),
        ("Real GDP per capita is a better measure of living standards than nominal GDP because it", "adjusts for prices and population", ["includes transfer payments", "counts used goods", "ignores inflation"],
         "It measures output per person in constant prices."),
    ])(R, lv)


# ====================================================================== Macro: AD-AS and multipliers
def multiplier(R, lv):
    mpc = R.choice([F(1, 2), F(3, 4), F(4, 5), F(9, 10), F(2, 3), F(3, 5)])
    C = R.choice(COUNTRIES)
    mps = 1 - mpc
    m = 1 / mps
    d = R.choice([10, 20, 25, 50, 100, 200, 40, 5])
    k = R.randrange(7)
    if k == 0:
        return nm("In %s, the marginal propensity to consume is %s. What is the spending multiplier?" % (C, num(float(mpc))), float(m), [float(1 / mpc), float(mpc * m), float(m - 1)], num,
                  "Multiplier = 1/(1 − MPC) = 1/%s = %s." % (num(float(mps)), num(float(m))))
    if k == 1:
        return nm("In %s, the MPC is %s. Government spending rises by %s. By how much can real GDP rise at most?" % (C, num(float(mpc)), B(d)), float(m * d), [d, float(mpc * d), float(m * d / 2)], B,
                  "ΔGDP = multiplier × ΔG = %s × %s = %s." % (num(float(m)), B(d), B(float(m * d))))
    if k == 2:
        tm = mpc / mps
        return nm("In %s, the MPC is %s. Taxes are cut by %s. By how much can real GDP rise at most?" % (C, num(float(mpc)), B(d)), float(tm * d), [float(m * d), d, float(mps * d)], B,
                  "Tax multiplier = MPC/MPS = %s, so ΔGDP = %s × %s = %s (smaller than the spending effect because part of the tax cut is saved)." % (num(float(tm)), num(float(tm)), B(d), B(float(tm * d))))
    if k == 3:
        gap = R.choice([100, 200, 300, 400, 500, 50])
        need = F(gap) / m
        return nm("In %s, the MPC is %s and real GDP is %s below full employment. What increase in government spending would close the gap?" % (C, num(float(mpc)), B(gap)), float(need), [gap, float(gap * m), float(need * 2)], B,
                  "ΔG = gap ÷ multiplier = %s ÷ %s = %s." % (B(gap), num(float(m)), B(float(need))))
    if k == 4:
        return nm("In %s, government spending and taxes both rise by %s. With the simple balanced-budget multiplier, by how much does real GDP change?" % (C, B(d)), d, [0, float(m * d), float(2 * m * d)], B,
                  "The balanced-budget multiplier is 1, so GDP rises by %s." % B(d))
    if k == 5:
        return nm("In %s, the MPS is %s. What is the spending multiplier?" % (C, num(float(mps))), float(m), [float(mps), float(1 / mpc), float(m * 2)], num, "Multiplier = 1/MPS = %s." % num(float(m)))
    inc = R.choice([100, 200, 400, 1000, 50])
    c = mpc * inc
    return nm("In %s, disposable income rises by %s and consumption rises by %s. What is the MPC?" % (C, M(inc), M(float(c))), float(mpc), [float(mps), float(1 / mpc), float(c)], num,
              "MPC = ΔC/ΔDI = %s/%s = %s." % (M(float(c)), M(inc), num(float(mpc))))


AD_EV = [("consumer confidence rises", "AD", +1), ("household wealth falls after a stock market crash", "AD", -1), ("the government increases spending on roads", "AD", +1),
         ("personal income taxes are raised", "AD", -1), ("business expectations of future profits improve", "AD", +1), ("foreign incomes rise, so exports increase", "AD", +1),
         ("the domestic currency appreciates, so net exports fall", "AD", -1), ("the central bank lowers interest rates", "AD", +1), ("interest rates rise and investment falls", "AD", -1),
         ("transfer payments are cut", "AD", -1)]
AS_EV = [("the price of oil rises sharply", "SRAS", -1), ("nominal wages fall", "SRAS", +1), ("productivity rises with new technology", "SRAS", +1),
         ("a drought destroys crops across the country", "SRAS", -1), ("business taxes rise", "SRAS", -1), ("the government subsidizes businesses", "SRAS", +1),
         ("workers expect higher inflation and demand higher wages", "SRAS", -1)]


def adas(R, lv):
    k = R.randrange(5)
    Cn = R.choice(COUNTRIES)
    ev, curve, d = R.choice(AD_EV + AS_EV)
    if k < 2:
        if curve == "AD":
            P, Y = ("rises", "rises") if d > 0 else ("falls", "falls")
        else:
            P, Y = ("falls", "rises") if d > 0 else ("rises", "falls")
        ans = "The price level %s and real output %s" % (P, Y)
        opts = ["The price level rises and real output rises", "The price level rises and real output falls", "The price level falls and real output rises", "The price level falls and real output falls"]
        return item("In %s, %s. What happens in the short run?" % (Cn, ev), ans, shuf(R, [o for o in opts if o != ans]),
                    "This shifts %s %s." % ("aggregate demand" if curve == "AD" else "short-run aggregate supply", "right" if d > 0 else "left"))
    if k == 2:
        ans = "%s shifts %s" % ("Aggregate demand" if curve == "AD" else "Short-run aggregate supply", "right" if d > 0 else "left")
        opts = ["Aggregate demand shifts right", "Aggregate demand shifts left", "Short-run aggregate supply shifts right", "Short-run aggregate supply shifts left"]
        return item("In %s, %s. Which curve shifts, and which way?" % (Cn, ev), ans, shuf(R, [o for o in opts if o != ans]),
                    "Spending changes shift AD; changes in production costs shift SRAS.")
    if k == 3:
        gap = R.choice(["recessionary", "inflationary"])
        ans = "expansionary fiscal policy, such as more government spending or lower taxes" if gap == "recessionary" else "contractionary fiscal policy, such as less government spending or higher taxes"
        w = ["contractionary fiscal policy, such as less government spending or higher taxes" if gap == "recessionary" else "expansionary fiscal policy, such as more government spending or lower taxes",
             "selling government bonds to raise interest rates" if gap == "recessionary" else "buying government bonds to lower interest rates", "doing nothing, because gaps never close"]
        return item("%s has a%s %s gap. Which fiscal policy would close it?" % (Cn, "" if gap[0] not in "aeiou" else "n", gap), ans[0].upper() + ans[1:], [x[0].upper() + x[1:] for x in w],
                    "A %s gap means output is %s full employment." % (gap, "below" if gap == "recessionary" else "above"))
    return bank([
        ("The long-run aggregate supply curve is vertical at", "full-employment (potential) output", ["zero output", "the price level", "the natural rate of interest"], "In the long run output does not depend on the price level."),
        ("In the long run, if the economy is in a recessionary gap with no policy action,", "nominal wages fall, SRAS shifts right and output returns to potential",
         ["AD shifts right by itself", "LRAS shifts left", "the price level rises"], "Flexible wages restore full employment."),
        ("Stagflation is caused by", "a leftward shift of short-run aggregate supply", ["a rightward shift of AD", "a rightward shift of LRAS", "a fall in the money supply only"],
         "Output falls while the price level rises."),
        ("Aggregate demand slopes downward partly because of", "the wealth effect, the interest rate effect and the exchange rate effect", ["the law of diminishing returns", "rising wages", "the multiplier"],
         "A lower price level raises real wealth, lowers interest rates and makes exports cheaper."),
        ("An automatic stabilizer is", "a tax or transfer that changes with income without new laws, such as unemployment benefits", ["a change in the money supply", "a new spending bill", "a tariff"],
         "They soften the business cycle automatically."),
        ("Crowding out occurs when", "government borrowing raises interest rates and reduces private investment", ["taxes are cut", "the central bank buys bonds", "exports rise"],
         "Higher real interest rates discourage investment."),
        ("A rightward shift of the long-run aggregate supply curve is caused by", "more resources or better technology", ["higher government spending", "a lower price level", "higher interest rates"],
         "Potential output grows."),
    ])(R, lv)


# ====================================================================== Macro: financial sector
def banking(R, lv):
    rr = R.choice([F(1, 10), F(1, 5), F(1, 4), F(1, 20), F(1, 8)])
    rrp = num(float(rr * 100))
    BK = R.choice(["First National", "Main Street Bank", "Harbor Bank", "Union Savings", "Valley Bank", "Citizens Bank", "Summit Bank", "Prairie Bank"])
    Cn = R.choice(COUNTRIES)
    k = R.randrange(7)
    if k == 0:
        return nm("In %s, the required reserve ratio is %s%%. What is the money multiplier?" % (Cn, rrp), float(1 / rr), [float(rr), float(1 / rr) / 2, float(1 / (1 - rr))], num, "Money multiplier = 1/rr = %s." % num(float(1 / rr)))
    if k == 1:
        dep = R.choice([1000, 5000, 10000, 2000, 100000, 50000])
        req = rr * dep
        return nm("%s receives a new deposit of %s. The required reserve ratio is %s%%. How much can it lend?" % (BK, M(dep), rrp), float(dep - req), [float(req), dep, float(dep / rr)], M,
                  "Required reserves = %s × %s = %s, so excess reserves (loanable) = %s." % (rrp + "%", M(dep), M(float(req)), M(float(dep - req))))
    if k == 2:
        ex = R.choice([1000, 2000, 5000, 10000, 500])
        return nm("%s has %s in excess reserves and the reserve ratio is %s%%. What is the maximum change in the money supply from new loans?" % (BK, M(ex), rrp), float(ex / rr), [ex, float(ex * rr), float(ex / rr - ex)], M,
                  "Maximum change = excess reserves × money multiplier = %s × %s = %s." % (M(ex), num(float(1 / rr)), M(float(ex / rr))))
    if k == 3:
        b = R.choice([10, 20, 50, 100, 5])
        return nm("The central bank of %s buys %s of government bonds from banks. The reserve ratio is %s%%. What is the maximum increase in the money supply?" % (Cn, B(b), rrp), float(b / rr), [b, float(b * rr), float(b / rr) * 2], B,
                  "The banks get %s in new excess reserves, multiplied by %s." % (B(b), num(float(1 / rr))))
    if k == 4:
        dep = R.choice([1000, 400, 2000, 600])
        Rv = R.choice([200, 300, 500, 150])
        if Rv > dep:
            return None
        req = rr * dep
        ex = Rv - req
        if ex <= 0:
            return None
        return nm("%s has deposits of %s and reserves of %s. The required reserve ratio is %s%%. What are its excess reserves?" % (BK, M(dep), M(Rv), rrp), float(ex), [float(req), Rv, float(dep - Rv)], M,
                  "Required reserves = %s; excess = %s − %s = %s." % (M(float(req)), M(Rv), M(float(req)), M(float(ex))))
    if k == 5:
        rows = [("The central bank buys government bonds on the open market", "The money supply increases and interest rates fall"),
                ("The central bank sells government bonds on the open market", "The money supply decreases and interest rates rise"),
                ("The central bank lowers the discount rate", "Banks borrow more reserves, so the money supply increases"),
                ("The central bank raises the required reserve ratio", "Banks can lend less, so the money supply decreases"),
                ("The central bank raises the interest rate it pays on reserves", "Banks hold more reserves, so lending and the money supply fall"),
                ("The central bank lowers the interest rate it pays on reserves", "Banks lend more, so interest rates fall")]
        i = R.randrange(len(rows))
        return item("%s. What is the most likely effect?" % rows[i][0], rows[i][1], shuf(R, [r[1] for j, r in enumerate(rows) if r[1] != rows[i][1]]),
                    "Expansionary policy lowers interest rates; contractionary policy raises them.")
    face = R.choice([1000, 100])
    rate = R.choice([4, 5, 6, 8, 10])
    return bank([
        ("When market interest rates rise, the prices of existing bonds", "fall", ["rise", "stay the same", "double"], "Old bonds paying lower rates become less attractive."),
        ("Which is included in M1?", "checkable deposits", ["savings deposits", "small time deposits", "government bonds"], "M1 = currency + checkable deposits (and, since 2020, savings deposits are counted in M1 by the Fed; on the exam, checkable deposits are the classic answer)."),
        ("The three functions of money are", "medium of exchange, unit of account and store of value", ["supply, demand and price", "saving, lending and borrowing", "income, wealth and credit"],
         "Money is used in trade, measures value and holds value over time."),
        ("In the money market, an increase in the demand for money (with a fixed supply) causes the nominal interest rate to", "rise", ["fall", "stay the same", "become zero"],
         "People sell bonds to hold more money."),
        ("In the loanable funds market, a larger government budget deficit causes the real interest rate to", "rise", ["fall", "stay the same", "become negative"],
         "Government borrowing increases the demand for loanable funds (or reduces supply)."),
        ("In the loanable funds market, an increase in private saving causes the real interest rate to", "fall", ["rise", "stay the same", "double"], "The supply of loanable funds shifts right."),
        ("A bond with a face value of %s pays %d%% interest each year. The annual payment is" % (M(face), rate), M(face * rate / 100), [M(face * rate), M(face / rate), M(face + face * rate / 100)],
         "Payment = %d%% × %s." % (rate, M(face))),
        ("Fiat money has value because", "the government declares it legal tender and people accept it", ["it is backed by gold", "it is made of valuable metal", "banks guarantee it"],
         "Its value comes from trust and law, not from the material."),
    ])(R, lv)


# ====================================================================== Macro: long run
def longrun(R, lv):
    k = R.randrange(6)
    Cn = R.choice(COUNTRIES)
    if k == 0:
        g = R.choice([1, 2, 3, 4, 5, 7, 10, 3.5, 2.5, 1.4])
        return nm("In %s, real GDP per person grows by %s%% a year. Using the rule of 70, about how many years will it take to double?" % (Cn, num(g)), 70 / g, [g * 70 / 10, 100 / g, 70 * g], lambda x: num(x) + " years",
                  "Doubling time ≈ 70 ÷ growth rate = 70 ÷ %s = %s years." % (num(g), num(70 / g)))
    if k == 1:
        Mv, V, Q = R.choice([200, 500, 1000, 400]), R.choice([2, 4, 5, 3]), R.choice([100, 200, 250, 400, 500])
        P = Mv * V / Q
        return nm("In %s, the money supply is %s, velocity is %d and real output is %d billion units. Using MV = PQ, what is the price level?" % (Cn, B(Mv), V, Q), P, [Mv * V, Mv / Q, Mv * V * Q], lambda x: M(x, 2) if x != int(x) else M(x),
                  "P = MV/Q = %s × %d / %d = %s." % (B(Mv), V, Q, M(P, 2) if P != int(P) else M(P)))
    if k == 2:
        g = R.choice([3, 5, 8, 10, 6])
        y = R.choice([1, 2, 3])
        return nm("In %s, velocity and real output are constant and the money supply grows %d%% a year. According to the quantity theory of money, what is the inflation rate?" % (Cn, g), g, [0, g + y, g / 2], pct,
                  "With V and Q fixed, the price level grows as fast as the money supply: %d%%." % g)
    if k == 3:
        d1, d2 = R.choice([(100, 140), (200, 250), (300, 320), (500, 450), (80, 120)])
        debt = R.choice([1000, 2000, 5000, 20000])
        def_ = R.choice([100, 200, 300])
        return nm("The government of %s has a debt of %s. This year it spends %s more than it collects in taxes. What is the debt at the end of the year?" % (Cn, B(debt), B(def_)), debt + def_, [debt, def_, debt - def_], B,
                  "The deficit adds to the debt: %s + %s = %s." % (B(debt), B(def_), B(debt + def_)))
    if k == 4:
        rows = [("Expansionary monetary policy in the short run", "moves the economy up along the short-run Phillips curve: lower unemployment, higher inflation"),
                ("An increase in expected inflation", "shifts the short-run Phillips curve to the right"),
                ("A negative supply shock, such as an oil price spike", "shifts the short-run Phillips curve to the right"),
                ("The long-run Phillips curve", "is vertical at the natural rate of unemployment"),
                ("A decrease in expected inflation", "shifts the short-run Phillips curve to the left"),
                ("A fall in aggregate demand in the short run", "moves the economy down along the short-run Phillips curve: higher unemployment, lower inflation")]
        i = R.randrange(len(rows))
        return item("Which describes the Phillips curve effect? %s" % rows[i][0], rows[i][1], shuf(R, [r[1] for j, r in enumerate(rows) if j != i]),
                    "The SRPC shows the short-run trade-off; the LRPC is vertical because no trade-off exists in the long run.")
    if R.random() < .55:
        return longrun2(R, Cn)
    return bank([
        ("Economic growth is best shown by", "a rightward shift of the long-run aggregate supply curve", ["a rightward shift of AD only", "a movement along the PPC", "a higher price level"], "Potential output rises."),
        ("Which policy most directly raises long-run economic growth?", "investing in human capital, such as education", ["printing more money", "raising tariffs", "cutting the labor force"],
         "Productivity depends on human capital, physical capital and technology."),
        ("Persistent large budget deficits can slow long-run growth because they", "raise real interest rates and crowd out private investment", ["lower the price level", "raise exports", "increase saving"],
         "Less investment means a smaller capital stock in the future."),
        ("In the long run, an increase in the money supply mainly affects", "the price level", ["real output", "the natural rate of unemployment", "productivity"], "Money is neutral in the long run."),
        ("The natural rate of unemployment is", "the unemployment rate when the economy is at full employment output", ["zero", "the lowest rate ever recorded", "the rate during a recession"],
         "It includes frictional and structural unemployment."),
        ("Supply-side fiscal policy aims to", "increase long-run aggregate supply through incentives to work, save and invest", ["shift AD left", "raise the price level", "lower productivity"],
         "Examples include lower marginal tax rates and investment tax credits."),
    ])(R, lv)


def longrun2(R, Cn):
    k = R.randrange(5)
    if k == 0:
        y1 = R.choice([40000, 50000, 20000, 10000, 60000])
        g = R.choice([1, 2, 3, 4, 5, 2.5])
        y2 = y1 * (1 + g / 100)
        return nm("In %s, real GDP per person rose from %s to %s in one year. What was the growth rate?" % (Cn, M(y1), M(y2)), g, [y2 - y1, g * 10, g / 2], pct,
                  "Growth = (%s − %s)/%s × 100 = %s%%." % (M(y2), M(y1), M(y1), num(g)))
    if k == 1:
        ng, inf = R.choice([(5, 2), (7, 3), (4, 1), (6, 4), (8, 5), (3, 1)])
        return nm("In %s, nominal GDP grew %d%% and the price level rose %d%%. About how fast did real GDP grow?" % (Cn, ng, inf), ng - inf, [ng + inf, ng, inf], pct,
                  "Real growth ≈ nominal growth − inflation = %d − %d = %d%%." % (ng, inf, ng - inf))
    if k == 2:
        G, T = R.choice([(1200, 1000), (900, 950), (4500, 3800), (2000, 1700), (600, 650)])
        d = G - T
        ans = ("a budget deficit of " + B(d)) if d > 0 else ("a budget surplus of " + B(-d))
        return item("The government of %s spends %s and collects %s in taxes this year. What is its budget balance?" % (Cn, B(G), B(T)), ans,
                    ["a budget surplus of " + B(abs(d)) if d > 0 else "a budget deficit of " + B(abs(d)), "a budget deficit of " + B(G + T), "a balanced budget"],
                    "Deficit = spending − tax revenue = %s." % B(d))
    if k == 3:
        debt, gdp_ = R.choice([(1000, 2000), (3000, 2500), (600, 1500), (4000, 5000), (900, 3000)])
        return nm("%s has a government debt of %s and GDP of %s. What is the debt-to-GDP ratio?" % (Cn, B(debt), B(gdp_)), debt / gdp_ * 100, [gdp_ / debt * 100, debt / gdp_, (gdp_ - debt) / gdp_ * 100 if gdp_ > debt else 10], pct,
                  "Ratio = %s ÷ %s × 100." % (B(debt), B(gdp_)))
    Mv, P, Q = R.choice([(500, 2, 1000), (200, 4, 250), (1000, 3, 2000), (400, 5, 400), (250, 2, 500)])
    return nm("In %s, the money supply is %s, the price level is %d and real output is %d billion units. What is the velocity of money?" % (Cn, B(Mv), P, Q), P * Q / Mv, [Mv / (P * Q), P * Q, Q / Mv], num,
              "V = PQ/M = %d × %d / %d = %s." % (P, Q, Mv, num(P * Q / Mv)))


# ====================================================================== Macro: open economy
BOP = [("A U.S. firm sells machines to Germany", "current account (export of goods)"), ("An American tourist pays for a hotel in Italy", "current account (import of services)"),
       ("A Japanese company builds a factory in Texas", "financial account (inflow)"), ("An American buys shares of a Korean company", "financial account (outflow)"),
       ("A U.S. resident receives interest from British bonds", "current account (investment income)"), ("A family in the U.S. sends money to relatives abroad", "current account (transfers)"),
       ("A Canadian buys a U.S. Treasury bond", "financial account (inflow)"), ("A U.S. company buys a mine in Chile", "financial account (outflow)"),
       ("A French student pays tuition to a U.S. university", "current account (export of services)"), ("Americans buy cars made in Japan", "current account (import of goods)")]


def openecon(R, lv):
    k = R.randrange(6)
    Cn = R.choice(COUNTRIES)
    if k == 0:
        ev, ans = R.choice(BOP)
        opts = ["current account (export of goods)", "current account (import of goods)", "current account (export of services)", "current account (import of services)",
                "financial account (inflow)", "financial account (outflow)", "current account (investment income)", "current account (transfers)"]
        main = ans.split(" (")[0]
        w = [o for o in opts if o != ans and o.split(" (")[0] != main][:2] + [o for o in opts if o != ans and o.split(" (")[0] == main][:1]
        return item("In the U.S. balance of payments, where is this recorded? %s." % ev, ans, shuf(R, w), "Trade in goods, services, income and transfers is in the current account; purchases of assets are in the financial account.")
    if k == 1:
        rows = [("U.S. interest rates rise relative to other countries", "demand for dollars rises and the dollar appreciates"),
                ("Americans buy more imported goods", "the supply of dollars rises and the dollar depreciates"),
                ("foreigners buy more U.S. exports", "demand for dollars rises and the dollar appreciates"),
                ("U.S. inflation is higher than inflation abroad", "U.S. goods become less attractive and the dollar depreciates"),
                ("foreign investors want to buy more U.S. stocks", "demand for dollars rises and the dollar appreciates"),
                ("the Federal Reserve lowers U.S. interest rates", "financial capital flows out and the dollar depreciates"),
                ("foreign incomes rise and they buy more U.S. goods", "demand for dollars rises and the dollar appreciates")]
        i = R.randrange(len(rows))
        return item("In the foreign exchange market, what happens to the dollar when %s?" % rows[i][0].replace("other countries", Cn).replace("inflation abroad", "inflation in " + Cn), rows[i][1][0].upper() + rows[i][1][1:],
                    shuf(R, [r[1][0].upper() + r[1][1:] for j, r in enumerate(rows) if r[1] != rows[i][1]]), "Anything that raises demand for dollars (or lowers their supply) makes the dollar appreciate.")
    if k == 2:
        rate = R.choice([F(1, 2), F(4, 5), F(5, 4), F(3, 2), F(3, 4), F(110), F(150), F(20)])
        cur = R.choice(["euros", "pounds", "pesos", "yen"])
        price = R.choice([20, 50, 100, 200, 30, 1000])
        v = price * rate
        return nm("If 1 dollar buys %s %s, how many %s does a %s item cost?" % (fr(rate) if rate.denominator != 1 else num(float(rate)), cur, cur, M(price)), float(v), [float(price / rate), price, float(v) * 2],
                  lambda x: num(x) + " " + cur, "Multiply by the exchange rate: %d × %s = %s %s." % (price, num(float(rate)), num(float(v)), cur))
    if k == 3:
        ans_ = R.choice(["appreciates", "depreciates"])
        a = "U.S. exports become more expensive to foreigners and net exports fall" if ans_ == "appreciates" else "U.S. exports become cheaper to foreigners and net exports rise"
        b = "U.S. exports become cheaper to foreigners and net exports rise" if ans_ == "appreciates" else "U.S. exports become more expensive to foreigners and net exports fall"
        return item("If the dollar %s, what happens to U.S. net exports?" % ans_, a, [b, "Net exports do not change", "Imports become more expensive for Americans"],
                    "A stronger dollar makes U.S. goods dearer abroad and imports cheaper at home.")
    if k == 4:
        X, Mi = R.choice([(300, 400), (500, 450), (200, 260), (800, 700), (150, 150)])
        nx = X - Mi
        return item("%s exports %s and imports %s of goods and services. What is its balance of trade?" % (Cn, B(X), B(Mi)),
                    ("a trade surplus of " + B(nx)) if nx > 0 else ("a trade deficit of " + B(-nx)) if nx < 0 else "balanced trade (zero)",
                    ["a trade surplus of " + B(abs(nx) or 50), "a trade deficit of " + B(X + Mi), "balanced trade (zero)" if nx else "a trade deficit of " + B(50)] if nx < 0 else
                    ["a trade deficit of " + B(abs(nx) or 50), "a trade surplus of " + B(X + Mi), "balanced trade (zero)" if nx else "a trade surplus of " + B(50)],
                    "Net exports = exports − imports = %s." % B(nx))
    if R.random() < .6:
        return open2(R, Cn)
    return bank([
        ("A current account deficit must be balanced by", "a financial (capital) account surplus", ["a larger current account deficit", "a fall in the money supply", "a budget surplus"],
         "The balance of payments sums to zero."),
        ("A tariff is", "a tax on imported goods", ["a limit on the quantity of imports", "a subsidy to exporters", "a tax on exports"], "Tariffs raise the price of imports."),
        ("A quota is", "a limit on the quantity of a good that can be imported", ["a tax on imports", "a payment to exporters", "an exchange rate"], "Quotas restrict quantity directly."),
        ("Higher U.S. real interest rates tend to cause", "financial capital to flow into the United States", ["capital to flow out of the United States", "the dollar to depreciate", "lower net capital inflow"],
         "Foreign savers seek the higher return."),
        ("A fixed exchange rate requires the central bank to", "buy or sell its currency to keep the rate at the target", ["let the market set the rate", "stop all trade", "set interest rates to zero"],
         "It intervenes in the foreign exchange market."),
        ("Appreciation of a currency means", "it buys more of other currencies than before", ["it buys less of other currencies", "its interest rate falls", "prices at home fall"], "The currency becomes stronger."),
    ])(R, lv)


def open2(R, Cn):
    k = R.randrange(4)
    cur = R.choice(["euros", "pounds", "pesos", "yen", "rupees", "won"])
    if k == 0:
        r1, r2 = R.choice([(100, 110), (100, 90), (0.8, 0.9), (20, 18), (1.25, 1.5), (120, 150), (0.5, 0.4)])
        ans = "The dollar appreciated" if r2 > r1 else "The dollar depreciated"
        return item("The exchange rate changes from 1 dollar = %s %s to 1 dollar = %s %s. What happened?" % (num(r1), cur, num(r2), cur), ans,
                    ["The dollar depreciated" if r2 > r1 else "The dollar appreciated", "The %s appreciated against every currency" % cur, "Nothing changed in value"],
                    "One dollar now buys %s %s, so the dollar %s." % ("more" if r2 > r1 else "fewer", cur, "gained value" if r2 > r1 else "lost value"))
    if k == 1:
        rate = R.choice([2, 4, 5, 10, 20, 100, 120])
        price = rate * R.choice([5, 10, 20, 50, 3, 8])
        return nm("A good costs %s %s in %s. If 1 dollar = %d %s, what does it cost in dollars?" % ("{:,}".format(price), cur, Cn, rate, cur), price / rate, [price * rate, price, price / rate * 2], M,
                  "Divide by the exchange rate: %s ÷ %d = %s." % ("{:,}".format(price), rate, M(price / rate)))
    if k == 2:
        gx, gm, inc, tr = R.choice([(200, 260, 30, -10), (500, 450, -20, 15), (120, 150, 10, -5), (800, 900, 40, -20), (300, 280, -15, 5)])
        ca = gx - gm + inc + tr
        return item("%s has exports %s, imports %s, net investment income %s and net transfers %s. What is its current account balance?" % (Cn, B(gx), B(gm), ("−" if inc < 0 else "") + B(abs(inc)), ("−" if tr < 0 else "") + B(abs(tr))),
                    ("a surplus of " if ca > 0 else "a deficit of ") + B(abs(ca)) if ca else "zero",
                    [("a deficit of " if ca > 0 else "a surplus of ") + B(abs(ca) or 10), ("a surplus of " if gx > gm else "a deficit of ") + B(abs(gx - gm)) if abs(gx - gm) != abs(ca) else "a deficit of " + B(abs(ca) + 20), "a surplus of " + B(gx + gm)],
                    "Current account = (exports − imports) + net income + net transfers = %s." % (("−" if ca < 0 else "") + B(abs(ca))))
    ca = R.choice([-200, -150, -80, 120, 60, -300])
    return item("%s has a current account balance of %s. Ignoring the small capital account, what must its financial account balance be?" % (Cn, ("−" if ca < 0 else "") + B(abs(ca))),
                ("a surplus (net inflow) of " if ca < 0 else "a deficit (net outflow) of ") + B(abs(ca)),
                [("a deficit (net outflow) of " if ca < 0 else "a surplus (net inflow) of ") + B(abs(ca)), "zero", ("a surplus (net inflow) of " if ca < 0 else "a deficit (net outflow) of ") + B(abs(ca) * 2)],
                "The balance of payments sums to zero, so the financial account offsets the current account.")


# ====================================================================== Micro: elasticity and markets
def elasticity(R, lv):
    g = R.choice(GOODS)
    k = R.randrange(8)
    if k == 0:
        p1, p2 = R.choice([(10, 12), (4, 5), (20, 25), (8, 10), (50, 60), (2, 3), (100, 80), (6, 4)])
        q1, q2 = R.choice([(100, 80), (50, 30), (200, 180), (40, 20), (1000, 900), (60, 40), (30, 50), (20, 30)])
        if (p2 - p1) * (q2 - q1) >= 0:
            q1, q2 = q2, q1
        e = abs(((q2 - q1) / ((q1 + q2) / 2)) / ((p2 - p1) / ((p1 + p2) / 2)))
        return nm("When the price of %s changes from %s to %s, the quantity demanded changes from %d to %d. Using the midpoint method, what is the price elasticity of demand (absolute value)?" % (g, M(p1), M(p2), q1, q2),
                  e, [1 / e, abs((q2 - q1) / q1) / abs((p2 - p1) / p1) if abs((q2 - q1) / q1) / abs((p2 - p1) / p1) != e else e + 0.5, abs(q2 - q1) / abs(p2 - p1)], lambda x: num(x, 2) if x < 10 else num(x),
                  "%%ΔQ = %d/%s and %%ΔP = %d/%s (midpoints), so |E| = %s." % (abs(q2 - q1), num((q1 + q2) / 2), abs(p2 - p1), num((p1 + p2) / 2), num(e, 2)))
    if k == 1:
        e = R.choice([0.2, 0.4, 0.5, 0.8, 1.5, 2, 3, 1, 0.3, 2.5])
        cls = "elastic" if e > 1 else "inelastic" if e < 1 else "unit elastic"
        return item("The price elasticity of demand for %s is %s (absolute value). Demand is" % (g, num(e)), cls,
                    shuf(R, [c for c in ["elastic", "inelastic", "unit elastic", "perfectly inelastic"] if c != cls]), "|E| &gt; 1 is elastic, |E| &lt; 1 is inelastic, |E| = 1 is unit elastic.")
    if k == 2:
        d = R.choice(["elastic", "inelastic", "unit elastic"])
        ch = R.choice(["raises", "lowers"])
        if d == "unit elastic":
            ans = "Total revenue stays the same"
        elif (d == "elastic") == (ch == "raises"):
            ans = "Total revenue falls"
        else:
            ans = "Total revenue rises"
        return item("Demand for %s is %s. If the seller %s the price, what happens to total revenue?" % (g, d, ch), ans,
                    shuf(R, [o for o in ["Total revenue rises", "Total revenue falls", "Total revenue stays the same", "Total revenue doubles"] if o != ans]),
                    "Total revenue test: with elastic demand, price and revenue move in opposite directions; with inelastic demand, they move together.")
    if k == 3:
        e = R.choice([-2, -1.5, -0.5, -0.8, 0.5, 1.2, 2, 0.3, -0.3])
        ans = "an inferior good" if e < 0 else ("a normal good (a necessity)" if e < 1 else "a normal good (a luxury)")
        return item("The income elasticity of demand for %s is %s. The good is" % (g, num(e)), ans,
                    shuf(R, [o for o in ["an inferior good", "a normal good (a necessity)", "a normal good (a luxury)", "a complement"] if o != ans]),
                    "Negative income elasticity means inferior; between 0 and 1 a necessity; above 1 a luxury.")
    if k == 4:
        a, b = R.choice([("coffee", "tea"), ("butter", "margarine"), ("cars", "gasoline"), ("printers", "ink cartridges"), ("hot dogs", "hot dog buns"), ("Coke", "Pepsi"),
                         ("tennis rackets", "tennis balls"), ("trains", "buses"), ("phones", "phone cases"), ("rice", "pasta")])
        comp = (a, b) in [("cars", "gasoline"), ("printers", "ink cartridges"), ("hot dogs", "hot dog buns"), ("tennis rackets", "tennis balls"), ("phones", "phone cases")]
        e = R.choice([-1.5, -0.8, -0.4, -2]) if comp else R.choice([0.5, 1.2, 0.8, 2])
        ans = "complements" if e < 0 else "substitutes"
        return item("The cross-price elasticity of demand between %s and %s is %s. The goods are" % (a, b, num(e)), ans, ["substitutes" if ans == "complements" else "complements", "unrelated goods", "inferior goods"],
                    "Positive cross-price elasticity means substitutes; negative means complements.")
    if k == 5:
        rows = [("a good with many close substitutes", "more elastic"), ("a necessity such as insulin", "more inelastic"), ("a good that takes a large share of income", "more elastic"),
                ("a good over a long period of time", "more elastic"), ("a good over a very short period", "more inelastic"), ("a narrowly defined brand", "more elastic"),
                ("a broadly defined category such as food", "more inelastic"), ("a luxury good", "more elastic"), ("an addictive good", "more inelastic")]
        x, ans = R.choice(rows)
        return item("Compared with other goods, demand for %s tends to be" % x, ans, ["more inelastic" if ans == "more elastic" else "more elastic", "perfectly elastic", "unit elastic"],
                    "Substitutes, time, budget share and luxury status make demand more elastic.")
    if k == 6:
        P, Q = R.choice([(10, 100), (20, 50), (5, 400), (8, 250), (15, 60)])
        P2, Q2 = P + R.choice([2, 5, -2, -3]), Q + R.choice([-20, -10, 10, 30])
        tr1, tr2 = P * Q, P2 * Q2
        return nm("At a price of %s, a firm sells %d units of %s. At %s it sells %d units. By how much does total revenue change?" % (M(P), Q, g, M(P2), Q2), abs(tr2 - tr1),
                  [abs(P2 - P) * Q, abs(Q2 - Q) * P, tr2], M, "TR = P × Q: %s then %s, a change of %s." % (M(tr1), M(tr2), M(abs(tr2 - tr1))))
    rows = [("price elasticity of supply is greater when", "producers have more time to adjust"), ("perfectly inelastic demand is shown by", "a vertical demand curve"),
            ("perfectly elastic demand is shown by", "a horizontal demand curve"), ("along a straight-line demand curve, demand is elastic", "in the upper (high-price) part"),
            ("total revenue is maximized on a straight-line demand curve where", "demand is unit elastic")]
    x, ans = R.choice(rows)
    return item("Complete the statement: %s" % x, ans, shuf(R, [r[1] for r in rows if r[1] != ans]), "%s %s." % (x[0].upper() + x[1:], ans))


def surplus(R, lv):
    g = R.choice(GOODS)
    a, b = R.choice([(20, 1), (30, 1), (40, 2), (60, 2), (50, 1), (24, 1), (100, 4)])
    c, d = R.choice([(0, 1), (2, 1), (4, 1), (0, 2), (6, 1)])
    # inverse demand P = a − bQ, supply P = c + dQ
    Q = F(a - c, b + d)
    if Q.denominator != 1:
        return None
    P = a - b * Q
    k = R.randrange(5)
    de, se = "P = %d − %sQ" % (a, "" if b == 1 else b), "P = %s%sQ" % ("%d + " % c if c else "", "" if d == 1 else d)
    if k == 0:
        cs = F(1, 2) * Q * (a - P)
        return nm("In the market for %s, demand is %s and supply is %s. What is consumer surplus at equilibrium?" % (g, de, se), float(cs), [float(cs * 2), float(Q * P), float(F(1, 2) * Q * (P - c))], M,
                  "Equilibrium: Q = %s, P = %s. CS = ½ × %s × (%d − %s) = %s." % (fr(Q), M(float(P)), fr(Q), a, fr(P), M(float(cs))))
    if k == 1:
        ps = F(1, 2) * Q * (P - c)
        if ps <= 0:
            return None
        return nm("In the market for %s, demand is %s and supply is %s. What is producer surplus at equilibrium?" % (g, de, se), float(ps), [float(ps * 2), float(Q * P), float(F(1, 2) * Q * (a - P))], M,
                  "Equilibrium: Q = %s, P = %s. PS = ½ × %s × (%s − %d) = %s." % (fr(Q), M(float(P)), fr(Q), fr(P), c, M(float(ps))))
    if k == 2:
        t = R.choice([2, 4, 6])
        Qt = F(a - c - t, b + d)
        if Qt <= 0:
            return None
        Pb = a - b * Qt
        Ps = Pb - t
        rev = t * Qt
        dwl = F(1, 2) * t * (Q - Qt)
        if R.random() < .5:
            return nm("In the market for %s, demand is %s and supply is %s. A per-unit tax of $%d is placed on sellers. How much tax revenue is collected?" % (g, de, se, t), float(rev),
                      [float(t * Q), float(dwl), float(rev * 2)], M, "With the tax, Q = %s, so revenue = $%d × %s = %s." % (fr(Qt), t, fr(Qt), M(float(rev))))
        return nm("In the market for %s, demand is %s and supply is %s. A per-unit tax of $%d is placed on sellers. What is the deadweight loss?" % (g, de, se, t), float(dwl),
                  [float(rev), float(dwl * 2), float(t * (Q - Qt))], M, "Quantity falls from %s to %s. DWL = ½ × $%d × %s = %s." % (fr(Q), fr(Qt), t, fr(Q - Qt), M(float(dwl))))
    if k == 3:
        cap = P - R.choice([2, 4, 6])
        if cap <= c:
            return None
        qd = F(a - cap, b)
        qs = F(cap - c, d)
        return nm("In the market for %s, demand is %s and supply is %s. A price ceiling of %s is imposed. How large is the shortage?" % (g, de, se, M(float(cap))), float(qd - qs),
                  [float(qd), float(qs), float(Q - qs)], lambda x: num(x) + " units", "At %s, Q<sub>d</sub> = %s and Q<sub>s</sub> = %s." % (M(float(cap)), fr(qd), fr(qs)))
    flo = P + R.choice([2, 4, 6])
    if flo >= a:
        return None
    qd = F(a - flo, b)
    qs = F(flo - c, d)
    return nm("In the market for %s, demand is %s and supply is %s. A price floor of %s is imposed. How large is the surplus?" % (g, de, se, M(float(flo))), float(qs - qd),
              [float(qs), float(qd), float(qs - Q)], lambda x: num(x) + " units", "At %s, Q<sub>s</sub> = %s and Q<sub>d</sub> = %s." % (M(float(flo)), fr(qs), fr(qd)))


def controls(R, lv):
    return bank([
        ("A binding price ceiling is set", "below the equilibrium price and causes a shortage", ["above the equilibrium price and causes a surplus", "at the equilibrium price", "below the equilibrium price and causes a surplus"],
         "Rent control is an example."),
        ("A binding price floor is set", "above the equilibrium price and causes a surplus", ["below the equilibrium price and causes a shortage", "at the equilibrium price", "above the equilibrium price and causes a shortage"],
         "The minimum wage is an example."),
        ("When a per-unit tax is placed on a good with very inelastic demand, most of the tax is paid by", "buyers", ["sellers", "the government", "neither group"], "The less elastic side bears more of the tax."),
        ("When a per-unit tax is placed on a good with very inelastic supply, most of the tax is paid by", "sellers", ["buyers", "the government", "neither group"], "The less elastic side bears more of the tax."),
        ("Deadweight loss is", "the loss of total surplus when output is not at the efficient quantity", ["the tax revenue collected", "consumer surplus", "the cost of production"],
         "It is surplus that no one receives."),
        ("A per-unit subsidy to producers shifts", "supply to the right, lowering price and raising quantity", ["demand to the left", "supply to the left", "demand to the right only"],
         "Producers get money for each unit sold."),
        ("Total surplus is maximized in a competitive market at", "the equilibrium quantity", ["any price ceiling", "the highest price", "zero output"], "Every unit with benefit above cost is traded."),
        ("A quota that limits sales below the equilibrium quantity", "raises price and creates deadweight loss", ["lowers price", "raises quantity", "removes deadweight loss"],
         "Fewer units are traded than is efficient."),
    ])(R, lv)


# ====================================================================== Micro: costs and perfect competition
def costs(R, lv):
    fc = R.choice([10, 20, 30, 40, 50, 60, 100])
    vc = [0]
    mcs = R.choice([[10, 8, 6, 8, 12, 18], [20, 15, 10, 15, 25, 40], [5, 4, 6, 9, 14, 20], [12, 10, 9, 11, 15, 21], [30, 20, 25, 35, 50, 70]])
    for m in mcs:
        vc.append(vc[-1] + m)
    tc = [fc + v for v in vc]
    q = R.randint(2, 6)
    k = R.randrange(6)
    good = R.choice(GOODS)
    table = "A firm’s total cost for 0 to 6 units of %s: " % good + ", ".join(M(t) for t in tc) + "."
    if k == 0:
        return nm("%s What is the marginal cost of unit %d?" % (table, q), mcs[q - 1], [tc[q], tc[q] / q, mcs[q - 2] if q > 1 else mcs[1]], M, "MC = TC(%d) − TC(%d) = %s − %s = %s." % (q, q - 1, M(tc[q]), M(tc[q - 1]), M(mcs[q - 1])))
    if k == 1:
        return nm("%s What is the average total cost of %d units?" % (table, q), tc[q] / q, [vc[q] / q, mcs[q - 1], fc / q], lambda x: M(x, 2) if x != int(x) else M(x),
                  "ATC = TC/Q = %s/%d." % (M(tc[q]), q))
    if k == 2:
        return nm("%s What is the average variable cost of %d units?" % (table, q), vc[q] / q, [tc[q] / q, fc / q, mcs[q - 1]], lambda x: M(x, 2) if x != int(x) else M(x),
                  "Fixed cost is %s (the cost at Q = 0), so VC = %s and AVC = %s/%d." % (M(fc), M(vc[q]), M(vc[q]), q))
    if k == 3:
        return nm("%s What is the fixed cost?" % table, fc, [tc[1], mcs[0], tc[-1]], M, "Fixed cost is the total cost when nothing is produced: %s." % M(fc))
    if k == 4:
        P = R.choice(sorted(set(mcs[2:])))
        # profit max: largest q where MC <= P (MC rising part)
        best = max(range(7), key=lambda x: (P * x - tc[x], x))
        if best < 2:
            return None
        return nm("A perfectly competitive firm sells at a price of %s. %s How many units maximize profit?" % (M(P), table), best, [best - 1 if best > 1 else best + 2, best + 1 if best < 6 else 1, 6 if best != 6 else 3],
                  lambda x: "%d unit%s" % (x, "" if x == 1 else "s"), "Produce while P ≥ MC (MC rising): profit is greatest at %d units." % best)
    labor = [0, 10, 25, 36, 44, 50, 54]
    L = R.randint(2, 6)
    return nm("A %s shop’s total output with 0 to 6 workers is %s. What is the marginal product of worker %d?" % (R.choice(["bakery", "bike", "pizza", "furniture", "print", "coffee", "shoe", "toy"]), ", ".join(map(str, labor)), L), labor[L] - labor[L - 1],
              [labor[L], labor[L] / L, labor[L - 1] - labor[L - 2] if L > 1 else 25], lambda x: num(x) + " units",
              "MP = %d − %d. Falling marginal product shows diminishing marginal returns." % (labor[L], labor[L - 1]))


def competition(R, lv):
    k = R.randrange(5)
    gd = R.choice(GOODS)
    if k == 0:
        P, Q, atc = R.choice([(10, 100, 8), (20, 50, 22), (15, 200, 12), (8, 400, 9), (30, 40, 25), (12, 150, 12)])
        pr = (P - atc) * Q
        ans = ("an economic profit of " + M(pr)) if pr > 0 else ("an economic loss of " + M(-pr)) if pr < 0 else "zero economic profit"
        w = ["an economic profit of " + M(abs(pr) or 100), "an economic loss of " + M(abs(pr) or 100), "zero economic profit", "an economic profit of " + M(P * Q)]
        return item("A perfectly competitive firm sells %d units of %s at %s each, and its average total cost is %s. The firm earns" % (Q, gd, M(P), M(atc)), ans, [x for x in w if x != ans],
                    "Profit = (P − ATC) × Q = (%s − %s) × %d = %s." % (M(P), M(atc), Q, M(pr)))
    if k == 1:
        P = R.choice([5, 8, 10, 12, 20])
        avc = R.choice([4, 6, 9, 11, 14, 22, 7])
        atc = avc + R.choice([2, 3, 5])
        if P >= atc:
            ans = "keep producing; it earns at least normal profit"
        elif P >= avc:
            ans = "keep producing in the short run; it covers variable costs and part of fixed costs"
        else:
            ans = "shut down in the short run; price is below average variable cost"
        opts = ["keep producing; it earns at least normal profit", "keep producing in the short run; it covers variable costs and part of fixed costs",
                "shut down in the short run; price is below average variable cost", "raise its price above the market price"]
        return item("A perfectly competitive %s producer faces a price of %s. At its best output, AVC = %s and ATC = %s. The firm should" % (gd, M(P), M(avc), M(atc)), ans[0].upper() + ans[1:],
                    [o[0].upper() + o[1:] for o in opts if o != ans], "Shut down only if P &lt; minimum AVC.")
    if k == 2:
        rev, exp, opp = R.choice([(200000, 150000, 60000), (100000, 70000, 20000), (500000, 420000, 50000), (80000, 60000, 30000)])
        acc = rev - exp
        eco = acc - opp
        if R.random() < .5:
            return nm("A firm has revenue of %s and explicit costs of %s. The owner gave up a %s salary elsewhere. What is the accounting profit?" % (M(rev), M(exp), M(opp)), acc, [eco, rev, exp - opp if exp > opp else opp], M,
                      "Accounting profit = revenue − explicit costs = %s." % M(acc))
        return item("A firm has revenue of %s and explicit costs of %s. The owner gave up a %s salary elsewhere. What is the economic profit?" % (M(rev), M(exp), M(opp)),
                    M(eco) if eco >= 0 else "−" + M(-eco), [M(acc), M(rev - opp), M(abs(eco) + opp)], "Economic profit = revenue − explicit costs − implicit costs = %s." % (M(eco) if eco >= 0 else "−" + M(-eco)))
    if k == 3:
        rows = [("In long-run equilibrium, a perfectly competitive firm produces where", "P = MC = minimum ATC", ["P > MC = minimum ATC", "MR = MC > ATC", "P = MC = minimum AVC"]),
                ("A perfectly competitive firm’s demand curve is", "perfectly elastic (horizontal) at the market price", ["perfectly inelastic (vertical) at the market quantity", "downward sloping like the market demand curve", "upward sloping above minimum AVC"]),
                ("For a perfectly competitive firm, marginal revenue equals", "the market price", ["half the market price", "average total cost", "the marginal cost at every output"]),
                ("If firms in a competitive industry earn economic profits,", "new firms enter, supply rises and price falls until profit is zero", ["firms leave, supply falls and price rises until profit grows", "the government sets a price floor to keep the profits", "demand falls until all firms make losses"]),
                ("If firms in a competitive industry have losses,", "some firms exit, supply falls and price rises until profit is zero", ["new firms enter, supply rises and price falls further", "the remaining firms raise output until losses grow", "demand rises at once and losses disappear"]),
                ("A competitive firm’s short-run supply curve is", "its MC curve above minimum AVC", ["its ATC curve above minimum MC", "its MC curve below minimum AVC", "its demand curve at the market price"]),
                ("Allocative efficiency occurs where", "P = MC", ["P = minimum ATC", "MR = 0", "P = AVC"]),
                ("Productive efficiency occurs where", "P = minimum ATC", ["P = MC", "MR = MC at maximum output", "P = maximum AVC"])]
        q, a, w = R.choice(rows)
        return item(q, a, shuf(R, w), q + " " + a + ".")
    return bank([
        ("Economies of scale occur when", "long-run average total cost falls as output increases", ["marginal cost rises", "average fixed cost rises", "output falls"],
         "Larger plants can spread costs and specialize."),
        ("Diminishing marginal returns occur when", "each additional worker adds less output than the one before", ["total output falls", "fixed costs rise", "the firm stops hiring"],
         "This happens in the short run with a fixed factor."),
        ("The marginal cost curve crosses the average total cost curve", "at the minimum of ATC", ["at the maximum of ATC", "where ATC is rising", "never"], "When MC &lt; ATC, ATC falls; when MC &gt; ATC, ATC rises."),
        ("Average fixed cost", "always falls as output increases", ["always rises", "stays constant", "equals marginal cost"], "The same fixed cost is spread over more units."),
        ("A sunk cost should", "be ignored when deciding how much to produce", ["be added to marginal cost", "be used to set price", "always lead to shutdown"],
         "It cannot be changed by the decision."),
        ("Normal profit means", "economic profit is zero, so all opportunity costs are covered", ["accounting profit is zero", "revenue is zero", "the firm makes a loss"],
         "The owner earns as much as in the next best use."),
    ])(R, lv)


# ====================================================================== Micro: imperfect competition
def game(R, lv):
    A, Bn = R.choice([("Firm A", "Firm B"), ("Acme", "Zenith"), ("Ridgeway", "Lakeside"), ("Nova", "Orbit"), ("Pine Co.", "Oak Co.")])
    s1, s2 = R.choice([("High price", "Low price"), ("Advertise", "Don’t advertise"), ("Expand", "Don’t expand"), ("Enter", "Stay out")])
    p = [[(R.randint(1, 12), R.randint(1, 12)) for _ in range(2)] for _ in range(2)]
    tab = ("Payoffs (%s, %s) in $ millions: (%s, %s) → (%d, %d); (%s, %s) → (%d, %d); (%s, %s) → (%d, %d); (%s, %s) → (%d, %d). The first strategy in each pair is %s’s."
           % (A, Bn, s1, s1, p[0][0][0], p[0][0][1], s1, s2, p[0][1][0], p[0][1][1],
              s2, s1, p[1][0][0], p[1][0][1], s2, s2, p[1][1][0], p[1][1][1], A))
    # A dominant?
    k = R.randrange(2)
    if k == 0:
        if p[0][0][0] > p[1][0][0] and p[0][1][0] > p[1][1][0]:
            ans = s1
        elif p[0][0][0] < p[1][0][0] and p[0][1][0] < p[1][1][0]:
            ans = s2
        else:
            ans = "No dominant strategy"
        opts = [s1, s2, "No dominant strategy", "Both strategies equally"]
        return item("%s What is %s’s dominant strategy?" % (tab, A), ans, [o for o in opts if o != ans],
                    "Compare %s’s payoffs for each choice of %s: %d vs %d and %d vs %d." % (A, Bn, p[0][0][0], p[1][0][0], p[0][1][0], p[1][1][0]))
    ne = []
    for i in range(2):
        for j in range(2):
            if p[i][j][0] >= p[1 - i][j][0] and p[i][j][1] >= p[i][1 - j][1]:
                ne.append((i, j))
    if len(ne) != 1:
        return None
    i, j = ne[0]
    S = [s1, s2]
    ans = "%s: %s, %s: %s" % (A, S[i], Bn, S[j])
    opts = ["%s: %s, %s: %s" % (A, S[a], Bn, S[b]) for a in range(2) for b in range(2)]
    return item("%s Which outcome is the Nash equilibrium?" % tab, ans, [o for o in opts if o != ans],
                "At a Nash equilibrium neither firm can do better by changing its own strategy alone.")


def monopoly(R, lv):
    a, b = R.choice([(100, 1), (120, 2), (80, 1), (60, 1), (200, 4), (90, 3), (150, 5)])
    mc = R.choice([10, 20, 30, 12, 40])
    if mc >= a:
        return None
    k = R.randrange(5)
    Q = F(a - mc, 2 * b)
    if Q.denominator != 1:
        return None
    P = a - b * Q
    de = "P = %d − %sQ" % (a, "" if b == 1 else b)
    gm = R.choice(["a patented drug", "the only cable network in town", "a rare mineral", "a local water utility", "a sports league", "a single bridge", "the only rail line", "a branded software"])
    de = de + " for " + gm
    if k == 0:
        return item("A monopoly faces demand %s. What is its marginal revenue?" % de, "MR = %d − %sQ" % (a, 2 * b), ["MR = %d − %sQ" % (a, "" if b == 1 else b), "MR = %d − %sQ" % (a, 4 * b), "MR = %d" % a],
                    "For a straight-line demand curve, MR has the same intercept and twice the slope.")
    if k == 1:
        return nm("A monopoly faces demand %s and constant marginal cost $%d. What quantity maximizes profit?" % (de, mc), int(Q), [int(F(a - mc, b)), int(Q) * 2 if int(Q) * 2 != int(F(a - mc, b)) else int(Q) + 5, int(Q) + 2],
                  lambda x: "%d units" % x, "Set MR = MC: %d − %dQ = %d, so Q = %s." % (a, 2 * b, mc, fr(Q)))
    if k == 2:
        return nm("A monopoly faces demand %s and constant marginal cost $%d. What price does it charge?" % (de, mc), float(P), [mc, float(a - 2 * b * Q), float(a - b * F(a - mc, b))], M,
                  "Q = %s from MR = MC; then read the price from demand: P = %d − %d(%s) = %s." % (fr(Q), a, b, fr(Q), M(float(P))))
    if k == 3:
        Qc = F(a - mc, b)
        dwl = F(1, 2) * (P - mc) * (Qc - Q)
        return nm("A monopoly faces demand %s and constant marginal cost $%d. What is the deadweight loss compared with the competitive outcome?" % (de, mc), float(dwl),
                  [float((P - mc) * Q), float(dwl * 2), float(F(1, 2) * (P - mc) * Q)], M, "Monopoly Q = %s, competitive Q = %s. DWL = ½ × (%s − $%d) × %s = %s." % (fr(Q), fr(Qc), M(float(P)), mc, fr(Qc - Q), M(float(dwl))))
    rows = [("A monopolist produces where", "MR = MC and charges the price on the demand curve", ["MR = MC and charges a price equal to MC", "P = MC and charges the price on the MR curve", "P = minimum ATC like a competitive firm"]),
            ("Compared with perfect competition, a monopoly", "charges a higher price and produces less", ["charges a lower price and produces more", "charges the same price and produces more", "charges a higher price and produces more"]),
            ("A natural monopoly exists when", "one firm can supply the whole market at a lower average cost than two or more firms", ["the government owns every firm in the market", "a firm controls a natural resource such as oil", "two firms agree to charge the same price"]),
            ("Perfect (first-degree) price discrimination", "turns all consumer surplus into producer surplus and removes deadweight loss", ["turns all producer surplus into consumer surplus", "raises deadweight loss above the single-price monopoly", "charges every buyer the same price"]),
            ("In long-run equilibrium, a monopolistically competitive firm", "earns zero economic profit and has excess capacity", ["earns economic profit and has no excess capacity", "produces at minimum ATC like a competitive firm", "earns losses and shuts down"]),
            ("A monopolistically competitive firm differs from a perfectly competitive firm because it", "sells a differentiated product and faces a downward-sloping demand curve",
             ["sells an identical product and faces a horizontal demand curve", "is the only seller and faces the whole market demand", "cannot choose its price at all"]),
            ("An oligopoly is a market with", "a few interdependent firms", ["many small independent firms", "one firm and no close substitutes", "one buyer and many sellers"]),
            ("A cartel is", "a group of firms that agree to act like a monopoly", ["a group of buyers that share information", "a government agency that sets prices", "a firm that sells many different products"]),
            ("Barriers to entry include", "patents, control of a key resource and economies of scale", ["low start-up costs and free information", "many small firms selling the same product", "perfect knowledge and free exit"]),
            ("A monopoly never produces on the part of the demand curve that is", "inelastic, because MR is negative there", ["elastic, because MR is positive there", "unit elastic, because MR is largest there", "above average total cost"]),
            ("Price discrimination requires", "market power, groups of buyers with different demand and no resale", ["perfect competition and identical buyers", "a price floor set by the government", "a horizontal demand curve"]),
            ("A regulated natural monopoly charging P = ATC", "earns zero economic profit", ["earns the largest possible profit", "earns a loss and needs a subsidy", "produces where MR = MC"])]
    q, a, w = R.choice(rows)
    return item(q + ":", a, shuf(R, w), q + " " + a + ".")


# ====================================================================== Micro: factor markets
def factors(R, lv):
    k = R.randrange(5)
    P = R.choice([2, 3, 4, 5, 10, 8])
    tp = [0] + list(sorted(R.sample(range(5, 30), 5), reverse=True))
    out = [0]
    for m in tp[1:]:
        out.append(out[-1] + m)
    L = R.randint(1, 5)
    tab = "A firm making %s has output with 0 to 5 workers of %s units. Each unit sells for $%d in a competitive market." % (R.choice(["bicycles", "chairs", "T-shirts", "loaves of bread", "candles", "mugs", "backpacks", "lamps", "skateboards", "phone cases", "baskets", "picture frames", "jars of jam", "scarves", "notebooks", "flower pots", "wooden toys", "sandals", "birdhouses", "pillows", "kites", "soap bars", "belts", "hats"]), ", ".join(map(str, out)), P)
    if k == 0:
        return nm("%s What is the marginal revenue product of worker %d?" % (tab, L), tp[L] * P, [tp[L], out[L] * P, tp[L] * P / 2 if tp[L] * P % 2 == 0 else tp[L] + P], M,
                  "MRP = MP × P = %d × $%d = %s." % (tp[L], P, M(tp[L] * P)))
    if k == 1:
        w = R.choice(sorted(set(m * P for m in tp[1:])))
        best = max(l for l in range(1, 6) if tp[l] * P >= w)
        return nm("%s The wage is %s. How many workers should the firm hire?" % (tab, M(w)), best, [best + 1 if best < 5 else best - 2, best - 1 if best > 1 else 3, 5 if best != 5 else 2],
                  lambda x: "%d workers" % x, "Hire while MRP ≥ wage. Worker %d has MRP %s; the next has less than the wage." % (best, M(tp[best] * P)))
    if k == 2:
        rows = [("The demand for labor is a derived demand because it", "depends on the demand for the product that labor produces", ["depends only on how many people want to work", "is set by the government", "never changes when product prices change"]),
                ("A profit-maximizing firm hires labor until", "MRP = MRC", ["MP = wage", "total product is largest", "MRP = 0"]),
                ("In a perfectly competitive labor market, a firm’s marginal resource cost equals", "the market wage", ["the marginal revenue product", "twice the market wage", "the average product of labor"]),
                ("A monopsony is", "a market with a single buyer of a resource", ["a market with a single seller of a good", "a market with many buyers and sellers", "a union of workers"]),
                ("Compared with a competitive labor market, a monopsony hires", "fewer workers at a lower wage", ["more workers at a higher wage", "the same number of workers at a higher wage", "more workers at a lower wage"]),
                ("An increase in the price of the product a worker makes", "increases the demand for that labor", ["decreases the demand for that labor", "increases the supply of that labor", "has no effect on that labor market"]),
                ("An increase in workers’ productivity", "shifts the demand for labor to the right", ["shifts the demand for labor to the left", "shifts the supply of labor to the left", "lowers the marginal revenue product"]),
                ("A firm uses the least-cost combination of labor and capital when", "MP<sub>L</sub>/P<sub>L</sub> = MP<sub>K</sub>/P<sub>K</sub>", ["MP<sub>L</sub> = MP<sub>K</sub>", "P<sub>L</sub> = P<sub>K</sub>", "MP<sub>L</sub> × P<sub>L</sub> = MP<sub>K</sub> × P<sub>K</sub>"])]
        q, a, w = R.choice(rows)
        return item(q + ":", a, shuf(R, w), q + " " + a + ".")
    if k == 3:
        mpl, pl, mpk, pk = R.choice([(20, 10, 30, 15), (12, 4, 30, 10), (40, 20, 20, 5), (15, 5, 24, 12), (18, 9, 30, 10)])
        r1, r2 = F(mpl, pl), F(mpk, pk)
        ans = "Use more labor and less capital" if r1 > r2 else "Use more capital and less labor" if r2 > r1 else "Keep the current combination"
        return item("For a firm, MP of labor = %d (wage $%d) and MP of capital = %d (rental price $%d). To minimize cost, it should" % (mpl, pl, mpk, pk), ans,
                    [o for o in ["Use more labor and less capital", "Use more capital and less labor", "Keep the current combination", "Hire only capital"] if o != ans],
                    "Compare MP per dollar: %s for labor and %s for capital." % (fr(r1), fr(r2)))
    rows = [("the minimum wage is raised above equilibrium in a competitive labor market", "unemployment in that market increases"),
            ("more workers enter an occupation", "the supply of labor shifts right and the wage falls"),
            ("a new technology raises the productivity of nurses", "demand for nurses rises and the wage rises"),
            ("the demand for houses falls", "the demand for construction workers falls"),
            ("immigration increases the number of farm workers", "the supply of farm labor rises and the wage falls")]
    x, ans = R.choice(rows)
    return item("What happens in the labor market when %s?" % x, ans[0].upper() + ans[1:], shuf(R, [r[1][0].upper() + r[1][1:] for r in rows if r[1] != ans]), "Think about which curve shifts.")


# ====================================================================== Micro: market failure
def failure(R, lv):
    k = R.randrange(6)
    if k == 0:
        rows = [("a lighthouse", "a public good"), ("national defense", "a public good"), ("a slice of pizza", "a private good"), ("fish in the open ocean", "a common resource"),
                ("cable TV", "a club (toll) good"), ("a crowded free public road", "a common resource"), ("a streaming service subscription", "a club (toll) good"),
                ("a pair of jeans", "a private good"), ("fireworks displays seen by a whole town", "a public good"), ("clean air", "a common resource")]
        x, ans = R.choice(rows)
        return item("How is %s best classified?" % x, ans, shuf(R, [o for o in ["a public good", "a private good", "a common resource", "a club (toll) good"] if o != ans]),
                    "Public goods are nonrival and nonexcludable; common resources are rival but nonexcludable; club goods are excludable but nonrival.")
    if k == 1:
        rows = [("a factory that pollutes a river", "a negative production externality: output is above the socially optimal level"),
                ("getting a flu vaccine", "a positive consumption externality: consumption is below the socially optimal level"),
                ("a homeowner planting a beautiful garden", "a positive consumption externality: consumption is below the socially optimal level"),
                ("a firm whose research is copied by other firms", "a positive production externality: output is below the socially optimal level"),
                ("loud music played late at night", "a negative consumption externality: consumption is above the socially optimal level"),
                ("driving a gasoline car in a crowded city", "a negative consumption externality: consumption is above the socially optimal level")]
        x, ans = R.choice(rows)
        return item("Which best describes %s?" % x, ans[0].upper() + ans[1:], shuf(R, [r[1][0].upper() + r[1][1:] for r in rows if r[1] != ans]),
                    "With negative externalities the market produces too much; with positive externalities it produces too little.")
    if k == 2:
        mpc_, mec = R.choice([(10, 4), (20, 5), (8, 3), (30, 10), (15, 6)])
        return nm("Making a good has a private marginal cost of $%d and an external cost of $%d per unit. What per-unit tax would make firms pay the full social cost?" % (mpc_, mec), mec,
                  [mpc_, mpc_ + mec, mec / 2], M, "A Pigouvian tax equal to the marginal external cost ($%d) makes MSC = MPC + tax." % mec)
    if k == 3:
        inc = R.choice([20000, 50000, 100000, 40000])
        t1, t2 = R.choice([(10, 20), (5, 10), (10, 30)])
        cut = inc // 2
        tax = cut * t1 / 100 + (inc - cut) * t2 / 100
        return nm("A tax system charges %d%% on the first %s of income and %d%% on income above that. How much tax does a person earning %s pay?" % (t1, M(cut), t2, M(inc)), tax,
                  [inc * t2 / 100, inc * t1 / 100, inc * (t1 + t2) / 100], M, "%d%% × %s + %d%% × %s = %s." % (t1, M(cut), t2, M(inc - cut), M(tax)))
    if k == 4:
        rows = [("A tax takes the same percentage of income from everyone", "proportional"), ("A tax takes a larger percentage of income as income rises", "progressive"),
                ("A tax takes a larger percentage of income from people with lower incomes", "regressive"), ("A sales tax on food, compared across incomes", "regressive"),
                ("The U.S. federal income tax with rising brackets", "progressive"), ("A flat 10% tax on all income", "proportional")]
        x, ans = R.choice(rows)
        return item("%s. This tax is" % x, ans, shuf(R, [o for o in ["progressive", "regressive", "proportional", "lump-sum"] if o != ans]),
                    "Compare the percentage of income paid at different incomes.")
    if R.random() < .7:
        return failure2(R, lv)
    return bank([
        ("The free-rider problem means that", "people can benefit from a public good without paying, so the market underprovides it", ["firms charge too much", "consumers buy too much", "the government overtaxes"],
         "Nonexcludable goods are hard to sell."),
        ("The tragedy of the commons describes", "the overuse of a common resource", ["the underuse of a public good", "monopoly pricing", "a price floor"], "Each user ignores the cost to others."),
        ("A Gini coefficient closer to 1 means", "greater income inequality", ["perfect equality", "higher GDP", "lower inflation"], "0 is perfect equality; 1 is perfect inequality."),
        ("A Lorenz curve farther from the line of equality shows", "more income inequality", ["less income inequality", "faster growth", "more competition"], "The gap measures inequality."),
        ("A per-unit subsidy equal to the marginal external benefit", "corrects a positive externality", ["creates deadweight loss", "corrects a negative externality", "has no effect"],
         "It brings output up to the socially optimal level."),
        ("The socially optimal quantity is where", "marginal social benefit equals marginal social cost", ["marginal private benefit equals price", "total revenue is greatest", "MSB is zero"],
         "This includes external costs and benefits."),
        ("Asymmetric information occurs when", "one side of a market knows more than the other", ["both sides know everything", "prices are fixed", "there are many sellers"],
         "Examples: used cars and insurance."),
        ("Moral hazard is", "taking more risk because someone else bears the cost", ["choosing the best insurance", "a tax on risky goods", "information that both sides share"],
         "Insured people may be less careful."),
    ])(R, lv)


def failure2(R, lv):
    g = R.choice(["paper", "steel", "chemicals", "electricity from coal", "cement", "plastic bags", "pesticides", "flights", "beef", "gasoline"])
    gp = R.choice(["flu shots", "college education", "home insulation", "bee keeping", "public parks", "solar panels", "after-school tutoring", "bike lanes"])
    a, b = R.choice([(100, 1), (120, 2), (80, 1), (60, 1), (90, 1), (150, 2)])
    c, d = R.choice([(10, 1), (20, 1), (0, 1), (30, 2), (12, 1)])
    e = R.choice([10, 20, 6, 12, 30])
    k = R.randrange(4)
    if k < 2:
        Qm = F(a - c, b + d)
        Qs = F(a - c - e, b + d)
        if Qs <= 0 or Qm.denominator != 1 or Qs.denominator != 1:
            return None
        if k == 0:
            return nm("For %s, marginal private benefit is P = %d − %sQ and marginal private cost is P = %d + %sQ. Each unit causes $%d of pollution damage. What is the socially optimal quantity?" % (g, a, "" if b == 1 else b, c, "" if d == 1 else d, e),
                      float(Qs), [float(Qm), float(Qm + (Qm - Qs)), float(Qs) / 2], lambda x: num(x) + " units",
                      "Add the external cost to MPC: MSC = %d + %sQ. Set MSB = MSC: Q = %s (the market makes %s)." % (c + e, "" if d == 1 else d, fr(Qs), fr(Qm)))
        dwl = F(1, 2) * e * (Qm - Qs)
        return nm("For %s, MPB is P = %d − %sQ and MPC is P = %d + %sQ, with an external cost of $%d per unit. What is the deadweight loss of the market outcome?" % (g, a, "" if b == 1 else b, c, "" if d == 1 else d, e),
                  float(dwl), [float(e * (Qm - Qs)), float(e * Qm), float(dwl) * 2], M, "The market makes %s units, the optimum is %s. DWL = ½ × $%d × %s = %s." % (fr(Qm), fr(Qs), e, fr(Qm - Qs), M(float(dwl))))
    if k == 2:
        Qm = F(a - c, b + d)
        Qs = F(a + e - c, b + d)
        if Qm.denominator != 1 or Qs.denominator != 1:
            return None
        return nm("For %s, MPB is P = %d − %sQ and MPC is P = %d + %sQ. Each unit gives others an external benefit of $%d. What is the socially optimal quantity?" % (gp, a, "" if b == 1 else b, c, "" if d == 1 else d, e),
                  float(Qs), [float(Qm), float(Qm - (Qs - Qm)) if Qm > Qs - Qm else float(Qs) * 2, float(Qs) + 5], lambda x: num(x) + " units",
                  "MSB = MPB + %d = %d − %sQ. Set MSB = MPC: Q = %s (the market makes only %s)." % (e, a + e, "" if b == 1 else b, fr(Qs), fr(Qm)))
    town = R.choice(["Riverton", "Maple Falls", "Cedar Point", "Lakeview", "Hillsdale", "Bay City"])
    mbs = R.sample([20, 30, 40, 50, 60, 80, 100, 120], 3)
    cost = R.choice([90, 120, 150, 200, 250, 300])
    tot = sum(mbs)
    ans = "Yes, because total marginal benefit (%s) is at least the cost" % M(tot) if tot >= cost else "No, because total marginal benefit (%s) is less than the cost" % M(tot)
    return item("Three residents of %s value a new streetlight at %s, %s and %s. It costs %s. Should it be provided?" % (town, M(mbs[0]), M(mbs[1]), M(mbs[2]), M(cost)), ans,
                ["No, because no single resident values it at the full cost", "Yes, because one resident values it the most", "No, because public goods should never be provided"] if tot >= cost else
                ["Yes, because each resident gets some benefit", "Yes, because public goods should always be provided", "No, because no single resident values it at the full cost"],
                "For a public good, add everyone’s marginal benefit and compare with the marginal cost.")


MAKERS = {"opp_cost": opp_cost, "ppc": ppc, "sd_shift": sd_shift, "sd_price": sd_price, "concepts": concepts, "utility": utility,
          "gdp": gdp, "multiplier": multiplier, "adas": adas, "banking": banking, "longrun": longrun, "openecon": openecon,
          "elasticity": elasticity, "surplus": surplus, "controls": controls, "costs": costs, "competition": competition, "game": game,
          "monopoly": monopoly, "factors": factors, "failure": failure}


def money2(R, lv):
    Cn = R.choice(COUNTRIES)
    k = R.randrange(5)
    if k == 0:
        dep = R.choice([500, 800, 1000, 2500, 4000]) * 1000
        rr = R.choice([5, 8, 10, 12, 15, 20])
        return nm("Banks in %s hold %s in checkable deposits and the required reserve ratio is %d%%. What are required reserves?" % (Cn, M(dep), rr), dep * rr / 100,
                  [dep - dep * rr / 100, dep / rr, dep * rr / 1000], M, "Required reserves = %d%% × %s = %s." % (rr, M(dep), M(dep * rr / 100)))
    if k == 1:
        cash, chk, sav, tim = R.choice([(200, 300, 900, 150), (150, 400, 700, 200), (500, 600, 1500, 300), (80, 120, 400, 60)])
        if R.random() < .5:
            return nm("In %s, currency held by the public is %s, checkable deposits %s, savings deposits %s and small time deposits %s. Using the traditional definition, what is M1?" % (Cn, B(cash), B(chk), B(sav), B(tim)),
                      cash + chk, [cash + chk + sav + tim, cash + chk + sav, chk], B, "Traditional M1 = currency + checkable deposits = %s." % B(cash + chk))
        return nm("In %s, currency held by the public is %s, checkable deposits %s, savings deposits %s and small time deposits %s. What is M2?" % (Cn, B(cash), B(chk), B(sav), B(tim)),
                  cash + chk + sav + tim, [cash + chk, cash + chk + sav, sav + tim], B, "M2 = M1 + savings deposits + small time deposits = %s." % B(cash + chk + sav + tim))
    if k == 2:
        face = R.choice([1000, 500, 100])
        c = R.choice([4, 5, 6, 8])
        r = R.choice([x for x in [2, 4, 5, 8, 10, 12] if x != c])
        # one-year bond: price = (face + coupon)/(1 + r)
        price = (face * (1 + c / 100)) / (1 + r / 100)
        ans = "below %s" % M(face) if r > c else "above %s" % M(face)
        return item("In %s, a one-year bond with face value %s pays %d%% interest. If market interest rates are now %d%%, the bond will sell for a price" % (Cn, M(face), c, r), ans,
                    ["above %s" % M(face) if r > c else "below %s" % M(face), "exactly %s" % M(face), "of zero"],
                    "Price ≈ (%s + %s)/(1.%02d) = %s. Bond prices move opposite to market interest rates." % (M(face), M(face * c / 100), r, M(price, 2)))
    if k == 3:
        rr = R.choice([10, 20, 25, 5])
        w = R.choice([100, 200, 500, 1000])
        return nm("In %s, a customer withdraws %s in cash from a bank, and the reserve ratio is %d%%. What is the maximum decrease in the money supply that can result from banks’ lending?" % (Cn, M(w), rr),
                  w * 100 / rr - w, [w * 100 / rr, w, w * rr / 100], M,
                  "Bank reserves fall by %s, so lending can contract by up to %s × %s; the cash itself is still money, so the net fall in money is %s." % (M(w), M(w), num(100 / rr), M(w * 100 / rr - w)))
    rows = [("the central bank buys bonds", "the money supply curve shifts right and the nominal interest rate falls"),
            ("the central bank sells bonds", "the money supply curve shifts left and the nominal interest rate rises"),
            ("nominal GDP rises, so people want more money for transactions", "money demand shifts right and the nominal interest rate rises"),
            ("people decide to hold more of their wealth in bonds instead of money", "money demand shifts left and the nominal interest rate falls")]
    x, a = R.choice(rows)
    return item("In %s’s money market, %s. What happens?" % (Cn, x), a[0].upper() + a[1:], shuf(R, [r[1][0].upper() + r[1][1:] for r in rows if r[1] != a]),
                "The money market sets the nominal interest rate where money supply meets money demand.")


def open3(R, lv):
    Cn = R.choice(COUNTRIES)
    g = R.choice(["steel", "sugar", "shoes", "rice", "cars", "cotton", "lumber", "TVs"])
    a, b = R.choice([(100, 1), (120, 2), (80, 1), (60, 1)])
    c, d = R.choice([(0, 1), (10, 1), (20, 1), (0, 2)])
    Pd = F(a - c, b + d) * d + c
    k = R.randrange(3)
    sup = ("%d + " % c if c else "") + ("" if d == 1 else str(d)) + "Q"
    Pw = R.choice([x for x in range(10, 60, 5) if x < Pd and x > c])
    if not Pw:
        return None
    qd, qs = F(a - Pw, b), F(Pw - c, d)
    if k == 0:
        return nm("In %s, the demand for %s is P = %d − %sQ and the domestic supply is P = %s. With free trade at a world price of $%d, how many units are imported?" % (Cn, g, a, "" if b == 1 else b, sup, Pw),
                  float(qd - qs), [float(qd), float(qs), float(qd + qs)], lambda x: num(x) + " units", "At $%d, Q<sub>d</sub> = %s and domestic Q<sub>s</sub> = %s; imports fill the gap." % (Pw, fr(qd), fr(qs)))
    if k == 1:
        t = R.choice([5, 10])
        P2 = Pw + t
        if P2 >= Pd:
            return None
        qd2, qs2 = F(a - P2, b), F(P2 - c, d)
        return nm("In %s, demand for %s is P = %d − %sQ and domestic supply is P = %s. The world price is $%d. A $%d tariff is imposed. How much tariff revenue is collected?" % (Cn, g, a, "" if b == 1 else b, sup, Pw, t),
                  float(t * (qd2 - qs2)), [float(t * (qd - qs)), float(t * qd2), float(qd2 - qs2)], M,
                  "With the tariff the price is $%d, imports = %s − %s = %s, revenue = $%d × %s." % (P2, fr(qd2), fr(qs2), fr(qd2 - qs2), t, fr(qd2 - qs2)))
    r1, r2 = R.choice([(100, 125), (100, 80), (2, 2.5), (50, 40), (10, 12)])
    ch = (r2 - r1) / r1 * 100
    cur = R.choice(["pesos", "rupees", "krona", "yuan"])
    return item("In %s, the exchange rate moves from 1 dollar = %s %s to 1 dollar = %s %s. By how much did the dollar %s against the %s?" % (Cn, num(r1), cur, num(r2), cur, "appreciate" if ch > 0 else "depreciate", cur.rstrip("s")),
                pct(abs(ch)), [pct(abs(r2 - r1)), pct(abs(ch) * 2), pct(abs((r2 - r1) / r2 * 100)) if abs((r2 - r1) / r2 * 100) != abs(ch) else pct(abs(ch) + 5)],
                "Percent change = (%s − %s)/%s × 100 = %s%%." % (num(r2), num(r1), num(r1), num(ch)))


def failure3(R, lv):
    k = R.randrange(4)
    nm_ = R.choice(["Ana", "Ben", "Chloe", "Dev", "Ella", "Femi", "Grace", "Hugo"])
    if k == 0:
        inc = R.choice([30000, 45000, 60000, 80000, 120000])
        tax = inc * R.choice([8, 10, 12, 15, 20, 25]) / 100
        return nm("%s earns %s and pays %s in income tax. What is the average tax rate?" % (nm_, M(inc), M(tax)), tax / inc * 100, [tax / inc * 10, inc / tax, tax / 1000], pct,
                  "Average tax rate = tax ÷ income × 100 = %s%%." % num(tax / inc * 100))
    if k == 1:
        sh = sorted(R.sample([3, 5, 8, 10, 12, 15, 18, 22, 25, 30, 40, 50], 5))
        sh[-1] = 100 - sum(sh[:-1])
        if sh[-1] <= sh[-2]:
            return None
        q = R.randint(1, 4)
        cum = sum(sh[:q])
        return nm("In %s, the five income quintiles (lowest to highest) receive %s of income. On the Lorenz curve, what share of income goes to the poorest %d%% of households?" % (R.choice(COUNTRIES), ", ".join("%d%%" % x for x in sh), 20 * q),
                  cum, [sh[q - 1], 20 * q, 100 - cum], pct, "The Lorenz curve adds the shares: %s = %d%%." % (" + ".join(map(str, sh[:q])), cum))
    if k == 2:
        meb = R.choice([5, 10, 15, 20, 25])
        g = R.choice(["vaccinations", "solar panels", "college courses", "electric buses", "home insulation"])
        return nm("Each unit of %s gives a marginal external benefit of $%d to third parties. What per-unit subsidy would lead the market to the socially optimal quantity?" % (g, meb), meb,
                  [meb * 2, meb / 2, meb + 10], M, "A subsidy equal to the marginal external benefit makes buyers or sellers count the external benefit.")
    t = R.choice([1, 2, 3])
    rows = [("a lump-sum tax of $500 on every adult", "regressive, because it is a larger share of a low income"),
            ("a 5% sales tax on all purchases", "regressive, because low-income households spend a larger share of income"),
            ("an income tax with rates of 10%, 20% and 30% on higher brackets", "progressive, because the average rate rises with income"),
            ("a 15% tax on every dollar of income", "proportional, because everyone pays the same percentage")]
    x, a = R.choice(rows)
    return item("How would economists classify %s?" % x, a[0].upper() + a[1:], shuf(R, [r[1][0].upper() + r[1][1:] for r in rows if r[1] != a]), "Compare the share of income paid at different incomes.")


MAKERS.update({"money2": money2, "open3": open3, "failure3": failure3})


def _body(think, ex, mist):
    from us_ap_own import body
    return body(think, ex, mist)


def _f(*qa):
    return [{"q": q, "a": a} for q, a in qa]


TEXT = {
    "e_basic": (_body(["<b>Scarcity forces choices</b>, and every choice has an <b>opportunity cost</b>: the value of the next best alternative.",
                       "A production possibilities curve shows the efficient combinations. Points inside mean idle resources; points outside are unattainable. More resources or better technology shift it out.",
                       "Countries gain from trade by specializing where their <b>opportunity cost is lower</b> (comparative advantage). In a market, demand and supply set the equilibrium price and quantity."],
                      [("Alpha can make 20 wheat or 40 cloth. What is the opportunity cost of 1 wheat?", ["It gives up 40 cloth for 20 wheat", "40 ÷ 20"], "2 cloth")],
                      ["Confusing absolute advantage (more output) with comparative advantage (lower opportunity cost).", "Shifting the demand curve when only the good’s own price changes.",
                       "Forgetting that a double shift leaves either price or quantity indeterminate."]),
                _f(("What is the difference between a change in demand and a change in quantity demanded?", "A change in the good’s own price moves along the demand curve (quantity demanded); a change in income, tastes, related prices, expectations or the number of buyers shifts the whole curve (demand)."),
                   ("How do I find comparative advantage?", "Work out each country’s opportunity cost of one unit of each good. The country with the lower opportunity cost has the comparative advantage in that good."),
                   ("Why is the PPC bowed outward?", "Resources are not equally suited to both goods, so producing more of one good costs more and more of the other (increasing opportunity cost)."))),
    "e_indicators": (_body(["<b>GDP</b> is the market value of all final goods and services produced within a country in a year: GDP = C + I + G + (X − M).",
                            "<b>Real GDP</b> removes the effect of prices: real GDP = nominal GDP ÷ deflator × 100. Inflation is the percent change in a price index such as the CPI.",
                            "The unemployment rate = unemployed ÷ labor force. Frictional and structural unemployment make up the natural rate; cyclical unemployment comes from recessions."],
                           [("C = $800B, I = $200B, G = $250B, X = $100B, M = $150B. GDP?", ["C + I + G = 1,250", "X − M = −50"], "$1,200 billion")],
                           ["Counting used goods, stocks or transfer payments in GDP.", "Dividing the unemployed by the whole population instead of the labor force.", "Subtracting inflation from the wrong rate when finding the real interest rate."]),
                     _f(("Why are intermediate goods not counted in GDP?", "Their value is already included in the price of the final good, so counting them would count the same production twice."),
                        ("What is the difference between nominal and real GDP?", "Nominal GDP uses current prices; real GDP uses constant (base-year) prices, so it changes only when output changes."),
                        ("Who is hurt by unexpected inflation?", "Lenders with fixed interest rates and people with fixed incomes, because the money they receive buys less."))),
    "e_adas": (_body(["Aggregate demand (AD) slopes down; short-run aggregate supply (SRAS) slopes up; long-run aggregate supply (LRAS) is vertical at full-employment output.",
                      "Spending changes shift AD; cost changes (oil prices, wages, productivity) shift SRAS. The short-run equilibrium is where AD meets SRAS.",
                      "The <b>spending multiplier</b> is 1/(1 − MPC); the <b>tax multiplier</b> is MPC/MPS. Expansionary fiscal policy closes a recessionary gap; contractionary policy closes an inflationary gap."],
                     [("MPC = 0.8 and G rises by $20 billion. Maximum change in GDP?", ["Multiplier = 1/(1 − 0.8) = 5", "5 × 20"], "$100 billion")],
                     ["Using the spending multiplier for a tax change.", "Shifting SRAS for a change in consumer spending.", "Forgetting that LRAS does not depend on the price level."]),
               _f(("Why is the tax multiplier smaller than the spending multiplier?", "When taxes are cut, households save part of the extra income, so the first round of spending is only MPC × ΔT."),
                  ("What causes stagflation?", "A leftward shift of SRAS, such as an oil price shock, raises the price level and lowers real output at the same time."),
                  ("How does the economy fix a recessionary gap without policy?", "In the long run, nominal wages and other input prices fall, SRAS shifts right and output returns to full employment."))),
    "e_money": (_body(["Money is a medium of exchange, a unit of account and a store of value. Banks keep a fraction of deposits as reserves and lend the rest.",
                       "The <b>money multiplier</b> is 1/reserve ratio, so new excess reserves can grow the money supply by excess reserves × 1/rr.",
                       "The central bank buys bonds to increase the money supply and lower interest rates, and sells bonds to do the opposite. Bond prices move opposite to interest rates."],
                      [("rr = 10% and a bank gets $1,000 in new deposits. How much can it lend?", ["Required reserves = 0.10 × 1,000 = 100", "1,000 − 100"], "$900")],
                      ["Multiplying the whole deposit (not excess reserves) by the multiplier.", "Thinking an open market purchase raises interest rates.", "Mixing up the money market (nominal rate) and the loanable funds market (real rate)."]),
                _f(("What does an open market purchase do?", "The central bank buys bonds, banks get more reserves, they lend more, the money supply rises and the interest rate falls."),
                   ("Why do bond prices fall when interest rates rise?", "Existing bonds pay a fixed amount, so buyers will only pay less for them when new bonds pay more."),
                   ("What is the difference between the money market and the loanable funds market?", "The money market sets the nominal interest rate from money supply and demand; the loanable funds market sets the real interest rate from saving and borrowing."))),
    "e_long": (_body(["The <b>short-run Phillips curve</b> shows a trade-off between inflation and unemployment; the <b>long-run Phillips curve</b> is vertical at the natural rate.",
                      "The quantity theory of money says MV = PQ; with V and Q fixed, faster money growth means higher inflation in the long run.",
                      "Budget deficits add to the national debt and can crowd out private investment. Long-run growth comes from more capital, human capital and technology."],
                     [("Growth of 2% a year. About how long to double?", ["Rule of 70", "70 ÷ 2"], "35 years")],
                     ["Shifting the LRPC when expected inflation changes (only the SRPC shifts).", "Confusing the deficit (one year) with the debt (the total).", "Thinking money growth raises real output in the long run."]),
               _f(("Why does the short-run Phillips curve shift?", "When people expect higher inflation, workers ask for higher wages, so every unemployment rate now comes with higher inflation."),
                  ("What is crowding out?", "Government borrowing raises real interest rates, which reduces private investment and can slow long-run growth."),
                  ("What causes long-run economic growth?", "Increases in physical capital, human capital, natural resources and technology raise productivity and shift LRAS right."))),
    "e_open": (_body(["The <b>balance of payments</b> has a current account (trade, income, transfers) and a financial account (purchases of assets). They balance each other.",
                      "In the foreign exchange market, more demand for dollars makes the dollar <b>appreciate</b>; more supply makes it <b>depreciate</b>.",
                      "A stronger dollar makes U.S. exports dearer and imports cheaper, so net exports fall. Higher U.S. interest rates attract foreign capital and raise demand for dollars."],
                     [("1 dollar = 100 yen. How many dollars does a 5,000 yen item cost?", ["Divide by the rate", "5,000 ÷ 100"], "$50")],
                     ["Saying the dollar appreciates when it buys fewer units of foreign currency.", "Putting foreign purchases of U.S. assets in the current account.", "Forgetting that a current account deficit means a financial account surplus."]),
               _f(("What makes a currency appreciate?", "Anything that raises demand for it or lowers its supply: higher interest rates at home, more exports, lower inflation at home or more foreign investment."),
                  ("Where does buying foreign stocks go in the balance of payments?", "In the financial account, as an outflow of capital."),
                  ("How do exchange rates affect net exports?", "Depreciation makes exports cheaper and imports dearer, so net exports rise; appreciation does the opposite."))),
    "u_basic": (_body(["Every choice has an opportunity cost. Economists decide at the margin: do one more unit if its <b>marginal benefit</b> is at least its <b>marginal cost</b>.",
                       "Consumers maximize utility when the <b>marginal utility per dollar</b> is equal for every good (MU<sub>x</sub>/P<sub>x</sub> = MU<sub>y</sub>/P<sub>y</sub>).",
                       "Specialization by comparative advantage lets both trading partners consume beyond their own production possibilities."],
                      [("MU of pizza = 20 at $4, MU of tacos = 18 at $2. What should the consumer do?", ["20/4 = 5 per dollar", "18/2 = 9 per dollar"], "Buy more tacos")],
                      ["Comparing total utility instead of marginal utility per dollar.", "Counting sunk costs in a decision at the margin.", "Thinking diminishing marginal utility means total utility falls."]),
                _f(("What is marginal analysis?", "Comparing the additional benefit with the additional cost of one more unit of an activity."),
                   ("How does a consumer maximize utility?", "By spending all income so that the last dollar spent on each good gives the same marginal utility."),
                   ("What is the difference between microeconomics and macroeconomics?", "Microeconomics studies individual consumers, firms and markets; macroeconomics studies the whole economy."))),
    "u_sd": (_body(["Price elasticity of demand measures how strongly quantity responds to price. Using the midpoint method, E = %ΔQ ÷ %ΔP.",
                    "If demand is elastic, a price rise lowers total revenue; if inelastic, it raises total revenue.",
                    "Consumer and producer surplus are triangles under demand and above supply. Taxes, ceilings and floors create <b>deadweight loss</b>."],
                   [("P rises from $10 to $12; Q falls from 100 to 80. Elasticity?", ["%ΔQ = 20/90", "%ΔP = 2/11"], "About 1.22 (elastic)")],
                   ["Dividing price change by quantity change.", "Saying the side with more elastic demand pays more of a tax (it pays less).", "Putting a binding price ceiling above equilibrium."]),
             _f(("What makes demand elastic?", "Many substitutes, a large share of income, a luxury good, a narrow market definition and more time to adjust."),
                ("Who pays a tax?", "The side of the market that is less elastic pays the larger share, no matter who sends the money to the government."),
                ("What is deadweight loss?", "The total surplus lost because fewer (or more) units are traded than at the efficient equilibrium."))),
    "u_cost": (_body(["MC = ΔTC/ΔQ, ATC = TC/Q, AVC = VC/Q. Diminishing marginal returns make MC rise, and MC crosses ATC and AVC at their minimums.",
                      "A firm maximizes profit where <b>MR = MC</b>. In perfect competition MR = P, so the firm produces where P = MC.",
                      "Shut down in the short run if P &lt; minimum AVC. In the long run, entry and exit drive economic profit to zero: P = minimum ATC."],
                     [("P = $10, ATC = $8, Q = 100. Profit?", ["(P − ATC) × Q", "(10 − 8) × 100"], "$200")],
                     ["Using ATC instead of AVC for the shutdown rule.", "Treating accounting profit as economic profit.", "Producing where total revenue is largest instead of where MR = MC."]),
               _f(("When should a firm shut down?", "In the short run, when price is below minimum average variable cost, because then producing loses more than the fixed cost."),
                  ("Why is economic profit zero in the long run in perfect competition?", "Profits attract new firms and losses make firms leave, until price equals minimum ATC."),
                  ("What is the difference between accounting and economic profit?", "Economic profit also subtracts implicit costs, such as the owner’s forgone salary."))),
    "u_imp": (_body(["A monopoly’s MR curve lies below demand (for a straight line, twice the slope). It produces where MR = MC and charges the price on the demand curve.",
                     "Compared with competition, a monopoly produces less, charges more and creates deadweight loss.",
                     "In an oligopoly firms are interdependent. A <b>dominant strategy</b> is best whatever the rival does; a <b>Nash equilibrium</b> is where neither player wants to change alone."],
                    [("Demand P = 100 − Q, MC = $20. Monopoly Q?", ["MR = 100 − 2Q", "100 − 2Q = 20"], "Q = 40, P = $60")],
                    ["Setting price where MR = MC on the MR curve instead of reading it from demand.", "Thinking every game has a dominant strategy for each player.", "Saying monopolistic competition earns long-run profit."]),
              _f(("How does a monopoly choose output and price?", "It produces the quantity where MR = MC, then charges the highest price buyers will pay for that quantity, read from the demand curve."),
                 ("How do I find a Nash equilibrium?", "Check each outcome: if neither player can improve its own payoff by switching alone, it is a Nash equilibrium."),
                 ("Why does a monopolistically competitive firm have excess capacity?", "In the long run it produces where its demand curve is tangent to ATC, to the left of minimum ATC."))),
    "u_factor": (_body(["The demand for labor is derived from the demand for the product. <b>MRP = MP × MR</b> (in a competitive product market, MP × P).",
                        "A firm hires until <b>MRP = MRC</b>; in a competitive labor market MRC equals the wage.",
                        "A monopsony is the only buyer of labor, so it hires fewer workers at a lower wage than a competitive market. The least-cost rule is MP<sub>L</sub>/P<sub>L</sub> = MP<sub>K</sub>/P<sub>K</sub>."],
                       [("MP of the 3rd worker = 8 units, P = $5, wage = $35. Hire?", ["MRP = 8 × 5 = 40", "40 ≥ 35"], "Yes")],
                       ["Using total product instead of marginal product.", "Comparing MRP with the price of the product instead of the wage.", "Thinking a monopsony pays a higher wage."]),
                 _f(("What is marginal revenue product?", "The extra revenue from hiring one more unit of a resource: its marginal product times the marginal revenue of the output."),
                    ("How many workers should a firm hire?", "Keep hiring while the MRP of the next worker is at least the marginal resource cost (the wage in a competitive market)."),
                    ("What is a monopsony?", "A market with one buyer of a resource, such as the only employer in a town. It hires fewer workers at a lower wage."))),
    "u_fail": (_body(["With a <b>negative externality</b> the market produces too much; with a <b>positive externality</b> too little. The socially optimal quantity is where MSB = MSC.",
                      "A Pigouvian tax equal to the marginal external cost (or a subsidy equal to the marginal external benefit) corrects the market.",
                      "Public goods are nonrival and nonexcludable, so free riders lead to underprovision. Taxes can be progressive, proportional or regressive."],
                     [("MPC = $10 and external cost = $4 per unit. What tax fixes the externality?", ["MSC = MPC + MEC", "tax = MEC"], "$4 per unit")],
                     ["Adding the external cost to the demand curve instead of the supply curve.", "Calling a good public just because the government provides it.", "Judging a tax by the amount paid instead of the share of income."]),
               _f(("What is a negative externality?", "A cost of producing or consuming a good that falls on people outside the market, such as pollution."),
                  ("What makes a good a public good?", "It is nonrival (one person’s use does not reduce another’s) and nonexcludable (people cannot be kept from using it)."),
                  ("What does the Gini coefficient measure?", "Income inequality, from 0 (perfect equality) to 1 (one household has all income)."))),
}
