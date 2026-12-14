# -*- coding: utf-8 -*-
"""SAT Math: Problem-Solving and Data Analysis (7 skills)."""
from fractions import Fraction as F
from math import gcd
from sci_common import lesson
from us_sat_h import (MI, TIER, mcq, X, Y, v, fr, N, D, R2, P, E, QN, W, pick, nz, money, tbl, grid_plot, com)

PSD = "Problem-Solving and Data Analysis"
NM = ["Ava", "Ben", "Carla", "Diego", "Emma", "Felix", "Grace", "Hugo", "Isla", "Jamal", "Kim", "Liam", "Maya", "Noah", "Olivia", "Priya",
      "Quinn", "Rosa", "Sam", "Tara", "Umar", "Vera", "Wes", "Yara", "Zoe"]


SING = {"feet": "foot", "yards": "yard", "hours": "hour", "minutes": "minute", "gallons": "gallon", "pounds": "pound", "miles": "mile", "days": "day",
        "kilometers": "kilometer", "liters": "liter"}


def rq(q, x):
    """ask for rounding when the answer is not an exact 2-place decimal"""
    return q if D(x, 2) is not None else q + " Round your answer to the nearest hundredth."


def dn(x):
    """decimal if it ends within 2 places, otherwise rounded to 2"""
    s = D(x, 2)
    return s if s is not None else R2(x)


# ============================================================ 9. ratios, rates, proportional relationships and units
CONV = [("feet", "inches", 12), ("yards", "feet", 3), ("hours", "minutes", 60), ("minutes", "seconds", 60), ("gallons", "quarts", 4),
         ("pounds", "ounces", 16), ("miles", "feet", 5280), ("days", "hours", 24), ("kilometers", "meters", 1000), ("liters", "milliliters", 1000)]
ITEMS = [("granola bars", 6), ("pens", 10), ("bottles of water", 12), ("light bulbs", 4), ("bagels", 6), ("batteries", 8), ("notebooks", 5), ("cans of soup", 3)]


def ratio(R, lv):
    k = pick(R, TIER(lv, ("unitrate", "prop", "conv"), ("prop", "conv", "speed", "recipe", "unitrate"), ("conv2", "speed", "density", "map", "ratio_parts"),
                     ("conv2", "density", "rate_conv", "ratio_parts", "map", "direct")))
    if k == "unitrate":
        it, n = R.choice(ITEMS)
        per = R.choice((F(5, 4), F(3, 2), F(2), F(9, 4), F(5, 2), F(3), F(7, 2), F(4), F(6), F(15, 4)))
        m = R.randint(2, 12) * n // n + R.randint(1, 3) * n
        cost = per * n
        tot = per * m
        q = "A pack of %d %s costs %s. At this rate, what is the cost of %d %s?" % (n, it, money(cost), m, it)
        return QN(q, tot, [cost * m, per, cost + m, tot + per], "Each one costs %s ÷ %d = %s. So %d cost %d × %s = <b>%s</b>." % (
            money(cost), n, money(per), m, m, money(per), money(tot)), f=money)
    if k == "prop":
        a, b = R.randint(2, 15), R.randint(2, 15)
        if a == b:
            return None
        c = a * R.randint(2, 12)
        ans = F(b * c, a)
        q = "The ratio of red tiles to blue tiles in a pattern is %d to %d. If the pattern has %d red tiles, how many blue tiles does it have?" % (a, b, c)
        if ans.denominator != 1:
            return None
        return QN(q, ans, [F(a * c, b), c + b - a, c * b], "Set up %s = %s. Cross-multiply: %d × %d = %d%s, so %s = <b>%s</b>." % (
            fr(a, b), fr(c, v("b")), b, c, a, v("b"), v("b"), N(ans)))
    if k == "conv":
        big, small, f = R.choice(CONV[:6])
        n = R.randint(2, 15) if f < 100 else R.randint(2, 9)
        if R.random() < 0.5:
            return QN("How many %s are in %d %s?" % (small, n, big), n * f, [F(n, f), n + f, n * f // 2 if n * f % 2 == 0 else None],
                      "Each %s is %d %s, so multiply: %d × %d = <b>%s</b> %s." % (SING[big], f, small, n, f, N(n * f), small), unit=" " + small)
        m = n * f
        return QN("How many %s are in %s %s?" % (big, com(m), small), n, [m * f, m - f, n * 2], "Divide by %d because each %s is %d %s: %s ÷ %d = <b>%d</b> %s." % (
            f, SING[big], f, small, com(m), f, n, big), unit=" " + big)
    if k == "speed":
        s = R.choice((30, 40, 45, 50, 55, 60, 65, 70, 12, 15, 18, 24))
        t = F(R.choice((1, 2, 3, 4, 5, 6, 9)), R.choice((1, 2, 4)))
        d = s * t
        mode = "drives" if s > 25 else "rides a bike"
        name = R.choice(NM)
        if R.random() < 0.5:
            return QN("%s %s at a constant speed of %d miles per hour. How many miles does %s travel in %s %s?" % (
                name, mode, s, name, N(t, True), "hour" if t == 1 else "hours"), d, [F(s, t), s + t, d * 2], "Distance = speed × time = %d × %s = <b>%s</b> miles." % (s, N(t, True), N(d, True)),
                f=lambda z: N(z, True) + (" mile" if z == 1 else " miles"))
        return QN("%s %s %s miles at a constant speed of %d miles per hour. How many hours does the trip take?" % (name, mode, N(d, True), s), t,
                  [t * 2, F(s, d) if d else None, t + 1], "Time = distance ÷ speed = %s ÷ %d = <b>%s</b> %s." % (N(d, True), s, N(t, True), "hour" if t == 1 else "hours"), f=lambda z: N(z, True) + (" hour" if z == 1 else " hours"))
    if k == "recipe":
        a = R.randint(2, 6)
        b = R.choice((4, 6, 8, 12))
        nb = R.choice((10, 12, 15, 18, 20, 24, 30, 36))
        if nb == b:
            return None
        cups = F(a * nb, b)
        if cups.denominator not in (1, 2, 4, 3):
            return None
        q = "A recipe uses %d cups of flour to make %d muffins. How many cups of flour are needed to make %d muffins at the same rate?" % (a, b, nb)
        return QN(q, cups, [F(b * nb, a), a * nb, a + nb - b], "Flour per muffin = %s cup. For %d muffins: %d × %s = <b>%s</b> cups." % (
            N(F(a, b)), nb, nb, N(F(a, b)), N(cups)), f=lambda z: N(z))
    if k == "conv2":
        mph = R.choice((15, 30, 45, 60, 75, 90))
        fps = F(mph * 5280, 3600)
        if R.random() < 0.5:
            return QN("A car travels at %d miles per hour. What is its speed in feet per second? (1 mile = 5,280 feet)" % mph, fps,
                      [mph * 5280, F(mph * 5280, 60), F(mph * 60, 5280) * 100], "Multiply by 5,280 to get feet per hour (%s), then divide by 3,600 seconds per hour: <b>%s</b> feet per second." % (
                          com(mph * 5280), N(fps, True)), f=lambda z: N(z, True))
        n = R.choice((2, 3, 4, 5, 6))
        sq = n * 9
        return QN("A rug has an area of %d square yards. What is its area in square feet? (1 yard = 3 feet)" % n, sq, [n * 3, n * 6, n * 27],
                  "One square yard is 3 feet × 3 feet = 9 square feet, so %d square yards = %d × 9 = <b>%d</b> square feet." % (n, n, sq), unit=" square feet")
    if k == "density":
        mat = R.choice((("A block of wood", "grams", "cubic centimeters"), ("A metal bar", "grams", "cubic centimeters"), ("A stone", "kilograms", "cubic meters")))
        dens = F(R.choice((5, 6, 7, 8, 9)), 10) if "wood" in mat[0] else (F(R.choice((27, 79, 89, 113, 193, 74, 87)), 10) if mat[1] == "grams" else R.choice((1600, 2400, 2700, 2600)))
        vol = R.randint(20, 300) if mat[1] == "grams" else F(R.randint(2, 20), 10)
        mass = dens * vol
        if R.random() < 0.5:
            return QN("%s has a density of %s %s per %s and a volume of %s %s. What is its mass, in %s?" % (
                mat[0], N(dens, True), mat[1], mat[2][:-1] if False else mat[2].replace("cubic centimeters", "cubic centimeter").replace("cubic meters", "cubic meter"),
                N(vol, True), mat[2], mat[1]), mass, [F(vol, dens), dens + vol, mass * 10],
                "Mass = density × volume = %s × %s = <b>%s</b> %s." % (N(dens, True), N(vol, True), dn(mass), mat[1]), f=dn)
        return QN("%s has a mass of %s %s and a volume of %s %s. What is its density, in %s per %s?" % (
            mat[0], dn(mass), mat[1], N(vol, True), mat[2], mat[1], mat[2].replace("cubic centimeters", "cubic centimeter").replace("cubic meters", "cubic meter")), dens,
            [mass * vol, F(vol, mass) * 100, dens * 10], "Density = mass ÷ volume = %s ÷ %s = <b>%s</b>." % (dn(mass), N(vol, True), N(dens, True)), f=lambda z: dn(z))
    if k == "map":
        inch = R.choice((F(1, 2), F(1), F(1, 4)))
        miles = R.choice((5, 8, 10, 12, 15, 20, 25, 40))
        d = F(R.randint(2, 30), 4)
        real = d / inch * miles
        q = rq("On a map, %s inch represents %d miles. Two towns are %s inches apart on the map. What is the actual distance between the towns, in miles?" % (N(inch), miles, N(d, True)), d / inch * miles)
        return QN(q, real, [d * miles, d * miles * inch, real / 2], "Each inch is %s miles. %s × %s = <b>%s</b> miles." % (
            N(miles / inch, True), N(d, True), N(miles / inch, True), dn(real)), f=dn)
    if k == "ratio_parts":
        a, b = R.sample(range(1, 10), 2)
        if gcd(a, b) != 1:
            return None
        tot = (a + b) * R.randint(3, 20)
        grp = R.choice((("boys", "girls", "students in a club"), ("cats", "dogs", "pets at a shelter"), ("fiction", "nonfiction", "books on a shelter shelf"),
                        ("red", "green", "apples in a crate")))
        if "shelter shelf" in grp[2]:
            grp = ("fiction books", "nonfiction books", "books on a shelf")
        q = "The ratio of %s to %s among the %d %s is %d : %d. How many %s are there?" % (grp[0], grp[1], tot, grp[2], a, b, grp[0])
        return QN(q, F(tot * a, a + b), [F(tot * b, a + b), F(tot, a), tot // (a + b)],
                  "There are %d + %d = %d parts, each worth %d ÷ %d = %d. %s: %d × %d = <b>%d</b>." % (
                      a, b, a + b, tot, a + b, tot // (a + b), grp[0][0].upper() + grp[0][1:], a, tot // (a + b), tot * a // (a + b)))
    if k == "rate_conv":
        gpm = R.choice((2, 3, 4, 5, 6, 8))
        hrs = R.choice((F(1, 2), F(3, 2), F(2), F(5, 2), F(3)))
        tot = gpm * 60 * hrs
        return QN("A pump moves water at %d gallons per minute. How many gallons does it move in %s hours?" % (gpm, N(hrs, True)), tot,
                  [gpm * hrs, gpm * 60, tot / 2], "%s hours = %s minutes. %d × %s = <b>%s</b> gallons." % (N(hrs, True), N(hrs * 60), gpm, N(hrs * 60), N(tot)), unit=" gallons")
    # direct
    k0 = R.randint(2, 9)
    x1, x2 = R.sample(range(2, 15), 2)
    y1 = k0 * x1
    return QN("The variable %s is directly proportional to %s. When %s = %d, %s = %d. What is %s when %s = %d?" % (Y, X, X, x1, Y, y1, Y, X, x2), k0 * x2,
              [y1 + x2 - x1, F(x2 * x1, y1), y1 * x2], "%s = %s%s with %s = %d ÷ %d = %d. So %s = %d × %d = <b>%d</b>." % (Y, v("k"), X, v("k"), y1, x1, k0, Y, k0, x2, k0 * x2))


def ratios(G):
    sets = G.sets([(1, ratio)])
    body = lesson(
        "<p>Find the <b>unit rate</b> (cost per item, miles per hour, grams per cubic centimeter) and multiply, or set up a <b>proportion</b> and cross-multiply. "
        "For unit conversions, multiply by a fraction equal to 1, such as 12 inches per foot, and check that the unwanted units cancel.</p>"
        "<p>Square units convert by the square of the factor: 1 square yard = 9 square feet. In a ratio %s : %s, there are %s + %s equal parts.</p>" % (
            v("a"), v("b"), v("a"), v("b")),
        [("6 bars cost $9. Cost of 10?", ["$1.50 each"], "$15"),
         ("60 miles per hour in feet per second", ["60 × 5,280 ÷ 3,600"], "88"),
         ("Boys : girls = 3 : 5, 40 students. Boys?", ["8 parts of 5"], "15")],
        ["Dividing when you should multiply in a unit conversion (check which unit is bigger).",
         "Converting square yards to square feet by multiplying by 3 instead of 9.",
         "Using the part-to-part ratio as if it were part-to-whole."])
    return dict(short="Ratios, Rates, Proportions and Units", title="SAT Math: Ratios, Rates, Proportional Relationships and Units",
                meta="SAT Math practice: 1000 questions on ratios, unit rates, proportions, speed, density, map scales and unit conversions, with every answer explained.",
                kb="Find the rate for one, then scale up",
                ks="Unit rate × amount, or a proportion. Convert units by multiplying by fractions equal to 1 so the old units cancel.",
                std="Solve problems with ratios, rates, proportional relationships and units, including unit conversions and derived units",
                body=body, sets=sets,
                faq=[("Are conversion factors given on the SAT?", "Usually yes for miles and feet, but you should know 12 inches = 1 foot, 3 feet = 1 yard and 60 minutes = 1 hour."),
                     ("How do I convert square units?", "Square the conversion factor: 1 square foot = 144 square inches."),
                     ("What is density?", "Mass divided by volume, for example grams per cubic centimeter.")])


# ============================================================ 10. percentages
def pct(R, lv):
    k = pick(R, TIER(lv, ("of", "what", "incr"), ("incr", "decr", "change", "sale", "what"), ("change", "orig", "succ", "tax", "of2"),
                     ("succ", "orig", "rel", "of2", "change", "tax")))
    if k == "of":
        p = R.choice((5, 10, 15, 20, 25, 30, 35, 40, 45, 60, 75, 80, 12, 8))
        n = R.randint(2, 60) * 20
        return QN("What is %d%% of %s?" % (p, com(n)), F(p * n, 100), [p * n, F(n, p), F(p * n, 10)],
                  "%d%% = %s. %s × %s = <b>%s</b>." % (p, D(F(p, 100)), D(F(p, 100)), com(n), dn(F(p * n, 100))), f=dn)
    if k == "what":
        n = R.choice((40, 50, 80, 120, 200, 250, 400, 500, 160, 75))
        p = R.choice((5, 10, 15, 20, 25, 30, 40, 60, 75, 80))
        part = F(p * n, 100)
        if part.denominator != 1:
            return None
        return QN("%s is what percent of %s?" % (N(part), com(n)), p, [F(n, part), 100 - p, F(p, 10)],
                  "%s ÷ %s = %s = <b>%d%%</b>." % (N(part), com(n), D(F(p, 100)), p), f=lambda z: N(z, True), unit="%")
    if k in ("incr", "decr"):
        n = R.randint(4, 60) * 10
        p = R.choice((5, 10, 15, 20, 25, 30, 40, 50))
        up = k == "incr"
        ans = n * F(100 + p if up else 100 - p, 100)
        thing = R.choice(("the price of a jacket", "the number of members of a club", "a town's water use", "the attendance at a game"))
        if "price" in thing:
            q = "The price of a jacket was %s. It was %s by %d%%. What is the new price?" % (money(n), "increased" if up else "decreased", p)
            fmt = money
        else:
            q = "Last year, %s was %s. This year it %s by %d%%. What is the new value?" % (thing, com(n), "increased" if up else "decreased", p)
            fmt = dn
        return QN(q, ans, [n * F(p, 100), n + p if up else n - p, n * F(100 - p if up else 100 + p, 100)],
                  "%s by %d%% means multiplying by %s: %s × %s = <b>%s</b>." % ("Increasing" if up else "Decreasing", p, D(F(100 + p if up else 100 - p, 100)),
                                                                            com(n), D(F(100 + p if up else 100 - p, 100)), fmt(ans)), f=fmt)
    if k == "change":
        a = R.randint(4, 50) * 10
        p = R.choice((5, 10, 12, 15, 20, 25, 30, 35, 40, 50, 60, 75))
        up = R.random() < 0.6
        b = a * F(100 + p if up else 100 - p, 100)
        if b.denominator != 1:
            return None
        return QN("The number of visitors to a museum went from %s to %s. What is the percent %s?" % (com(a), com(b), "increase" if up else "decrease"), p,
                  [F(abs(b - a) * 100, b), abs(b - a), F(b * 100, a)], "Percent change = change ÷ original = %s ÷ %s = %s = <b>%d%%</b>." % (
                      com(abs(b - a)), com(a), D(F(p, 100)), p), f=lambda z: dn(z), unit="%")
    if k == "sale":
        n = R.randint(8, 80) * 5
        p = R.choice((10, 15, 20, 25, 30, 40))
        ans = n * F(100 - p, 100)
        return QN("A pair of shoes regularly costs %s. They are on sale for %d%% off. What is the sale price?" % (money(n), p), ans,
                  [n * F(p, 100), n - p, n * F(100 + p, 100)], "%d%% off means you pay %d%%: %s × %s = <b>%s</b>." % (p, 100 - p, money(n), D(F(100 - p, 100)), money(ans)), f=money)
    if k == "orig":
        p = R.choice((10, 20, 25, 30, 40, 50, 15))
        orig = R.randint(4, 60) * 20
        sale = orig * F(100 - p, 100)
        if sale.denominator != 1:
            return None
        return QN("After a %d%% discount, a tablet costs %s. What was the price before the discount?" % (p, money(sale)), orig,
                  [sale * F(100 + p, 100), sale + p, sale + sale * F(p, 100) + 1 if sale * F(100 + p, 100) == sale + sale * F(p, 100) else sale + sale * F(p, 100)],
                  "The sale price is %d%% of the original: %s = %s%s. So %s = %s ÷ %s = <b>%s</b>." % (
                      100 - p, money(sale), D(F(100 - p, 100)), v("p"), v("p"), money(sale), D(F(100 - p, 100)), money(orig)), f=money)
    if k == "succ":
        p, q2 = R.choice((10, 20, 25, 30, 40, 50)), R.choice((10, 20, 25, 30, 40, 50))
        f = F(100 + p, 100) * F(100 - q2, 100)
        net = (f - 1) * 100
        if net == 0:
            return None
        word = "increase" if net > 0 else "decrease"
        q = ("The price of a stock rose %d%% on Monday and then fell %d%% on Tuesday. What was the overall percent change in price from the start of Monday to the end of Tuesday?" % (p, q2))
        ans = "%s%% %s" % (dn(abs(net)), word)
        wr = ["%d%% %s" % (abs(p - q2), "increase" if p > q2 else "decrease") if p != q2 else "0%% change",
              "%s%% %s" % (dn(abs(net)), "decrease" if net > 0 else "increase"), "%d%% increase" % (p + q2)]
        return mcq(q, ans, wr, "Multiply the factors: %s × %s = %s. That is a <b>%s</b>, not %d%% − %d%%." % (D(F(100 + p, 100)), D(F(100 - q2, 100)), D(f, 4), ans, p, q2))
    if k == "tax":
        n = R.randint(10, 120)
        d = R.choice((10, 20, 25))
        t = R.choice((5, 6, 8, 10))
        ans = n * F(100 - d, 100) * F(100 + t, 100)
        return QN("A game costs %s. It is on sale for %d%% off, and then %s %d%% sales tax is added to the sale price. What is the total cost?" % (money(n), d, "an" if t in (8, 11, 18) or 80 <= t < 90 else "a", t), ans,
                  [n * F(100 - d + t, 100), n * F(100 - d, 100), n * F(100 + d + t, 100) / 1, n - d + t],
                  "Sale price: %s × %s = %s. With tax: × %s = <b>%s</b>." % (money(n), D(F(100 - d, 100)), money(n * F(100 - d, 100)), D(F(100 + t, 100)), money(ans)), f=money)
    if k == "of2":
        p, q2 = R.choice((10, 20, 25, 40, 50, 75)), R.choice((10, 20, 30, 40, 50, 60, 80))
        n = R.randint(2, 30) * 100
        ans = n * F(p, 100) * F(q2, 100)
        return QN("What is %d%% of %d%% of %s?" % (p, q2, com(n)), ans, [n * F(p + q2, 100), n * F(p * q2, 100), n * F(q2, 100)],
                  "%s × %s × %s = <b>%s</b>." % (D(F(p, 100)), D(F(q2, 100)), com(n), dn(ans)), f=dn)
    # rel: x is p% greater than y, y is q% of z ...
    p = R.choice((10, 20, 25, 50, 60, 80))
    q2 = R.choice((20, 25, 40, 50, 60, 75, 80))
    tot = F(100 + p, 100) * F(q2, 100) * 100
    return QN("The number %s is %d%% greater than %s, and %s is %d%% of %s. %s is what percent of %s?" % (v("a"), p, v("b"), v("b"), q2, v("c"), v("a"), v("c")), tot,
              [p + q2, F(100 + p, 1) - q2 if F(100 + p, 1) - q2 > 0 else None, F(p * q2, 100), q2], "%s = %s%s and %s = %s%s, so %s = %s × %s%s = %s%s. That is <b>%s%%</b>." % (
                  v("a"), D(F(100 + p, 100)), v("b"), v("b"), D(F(q2, 100)), v("c"), v("a"), D(F(100 + p, 100)), D(F(q2, 100)), v("c"), D(tot / 100, 4), v("c"), dn(tot)),
              f=dn, unit="%")


def percentages(G):
    sets = G.sets([(1, pct)])
    body = lesson(
        "<p>Turn every percent into a <b>multiplier</b>: 30%% of → × 0.3, increase by 15%% → × 1.15, decrease by 20%% → × 0.8. "
        "Percent change = (new − old) ÷ old. To undo a change, divide by the multiplier (a price after 20%% off is 0.8 of the original).</p>"
        "<p>Successive changes multiply: up 20%% then down 20%% is 1.2 × 0.8 = 0.96, a 4%% decrease, not 0%%.</p>",
        [("Increase 250 by 12%", ["250 × 1.12"], "280"),
         ("$84 after 30% off. Original?", ["84 ÷ 0.7"], "$120"),
         ("Up 25%, then down 20%", ["1.25 × 0.8 = 1"], "no change")],
        ["Dividing by the new value instead of the original in a percent change.",
         "Adding 30% back to a sale price to find the original price.",
         "Adding and subtracting successive percents instead of multiplying."])
    return dict(short="Percentages", title="SAT Math: Percentages",
                meta="SAT Math practice: 1000 questions on percentages: percent of a number, percent increase and decrease, discounts, tax, original price and successive percent changes.",
                kb="Turn every percent into a multiplier",
                ks="Increase by p% = × (1 + p/100). Decrease = × (1 − p/100). Percent change is the change divided by the original value.",
                std="Use percentages to solve problems, including percent increase and decrease and percents of percents",
                body=body, sets=sets,
                faq=[("Why is 10% up then 10% down not zero?", "Because 1.1 × 0.9 = 0.99: the second change is taken from a bigger number, so the result is a 1% decrease."),
                     ("How do I find the original price before a discount?", "Divide the sale price by the multiplier. After 25% off, divide by 0.75."),
                     ("What is the quickest way to find a percent change?", "Divide the change by the original value, then multiply by 100.")])


# ============================================================ 11. one-variable data
def mean(xs):
    return F(sum(xs), len(xs))


def median(xs):
    s = sorted(xs)
    n = len(s)
    return F(s[n // 2]) if n % 2 else F(s[n // 2 - 1] + s[n // 2], 2)


def data1(R, lv):
    k = pick(R, TIER(lv, ("mean", "median", "range"), ("mean", "median", "missing", "addone", "freq"), ("missing", "outlier", "freq", "sd", "addone"),
                     ("outlier", "sd", "freq", "groups", "missing")))
    n = R.choice((5, 6, 7, 8, 9))
    xs = [R.randint(2, 40) for _ in range(n)]
    ctx = R.choice(("the numbers of points a player scored in %d games", "the ages, in years, of %d people in a group", "the numbers of books %d students read last month",
                    "the daily high temperatures, in °F, for %d days"))
    if "temperatures" in ctx:
        xs = [R.randint(45, 95) for _ in range(n)]
    if "ages" in ctx:
        xs = [R.randint(8, 70) for _ in range(n)]
    lst = ", ".join(str(x) for x in xs)
    intro = "The data below are %s: %s. " % (ctx % n, lst)
    if k == "mean":
        m = mean(xs)
        return QN(rq(intro + "What is the mean of the data?", m), m, [median(xs), F(sum(xs), n - 1), F(max(xs) + min(xs), 2)],
                  "Add the values (%d) and divide by %d: <b>%s</b>." % (sum(xs), n, dn(m)), f=dn)
    if k == "median":
        md = median(xs)
        return QN(intro + "What is the median of the data?", md, [F(xs[n // 2]), mean(xs), F(max(xs) - min(xs))],
                  "Put the values in order: %s. The middle value%s <b>%s</b>." % (", ".join(str(x) for x in sorted(xs)), " is" if n % 2 else "s average to", dn(md)), f=dn)
    if k == "range":
        return QN(intro + "What is the range of the data?", max(xs) - min(xs), [max(xs), max(xs) + min(xs), median(xs)],
                  "Range = greatest − least = %d − %d = <b>%d</b>." % (max(xs), min(xs), max(xs) - min(xs)), f=dn)
    if k == "missing":
        m = R.randint(10, 60)
        n2 = R.choice((4, 5, 6))
        rest = [R.randint(max(1, m - 15), m + 15) for _ in range(n2 - 1)]
        last = m * n2 - sum(rest)
        if last <= 0:
            return None
        return QN("The mean of %d numbers is %d. Four of them are %s. What is the remaining number?" % (n2, m, ", ".join(map(str, rest))) if n2 == 5 else
                  "The mean of %d numbers is %d. %d of them are %s. What is the remaining number?" % (n2, m, n2 - 1, ", ".join(map(str, rest))),
                  last, [m, m * (n2 - 1) - sum(rest) if m * (n2 - 1) - sum(rest) > 0 else None, mean(rest)],
                  "The total must be %d × %d = %d. The known numbers add to %d, so the last one is %d − %d = <b>%d</b>." % (n2, m, m * n2, sum(rest), m * n2, sum(rest), last), f=dn)
    if k == "addone":
        m = R.randint(60, 95)
        n2 = R.choice((4, 5, 6, 8, 9))
        new = R.randint(40, 100)
        nm = F(m * n2 + new, n2 + 1)
        return QN(rq("A student's mean score on %d tests is %d. After one more test with a score of %d, what is the student's new mean score?" % (n2, m, new), nm), nm,
                  [F(m + new, 2), F(m * n2 + new, n2), m], "Total before: %d × %d = %d. New total: %d + %d = %d. Divide by %d: <b>%s</b>." % (
                      n2, m, m * n2, m * n2, new, m * n2 + new, n2 + 1, dn(nm)), f=dn)
    if k == "freq":
        vals = sorted(R.sample(range(0, 7), 4))
        fs = [R.randint(1, 9) for _ in vals]
        tot = sum(fs)
        allv = [x for x, c in zip(vals, fs) for _ in range(c)]
        what = R.choice(("mean", "median"))
        t = tbl(["Number of pets", "Number of students"], [[str(x), str(c)] for x, c in zip(vals, fs)])
        q = "The table shows how many pets each student in a class has.%sWhat is the %s number of pets?" % (t, what)
        if what == "mean":
            m = mean(allv)
            return QN(rq(q, m), m, [F(sum(vals), 4), median(allv), F(sum(fs), 4)], "Multiply each value by its frequency and add: %d. Divide by the %d students: <b>%s</b>." % (
                sum(allv), tot, dn(m)), f=dn)
        md = median(allv)
        return QN(q, md, [mean(allv), F(vals[1] + vals[2], 2) if F(vals[1] + vals[2], 2) != md else F(max(fs)), F(sum(fs), 2)],
                  "There are %d students. Listing the values in order, the middle %s <b>%s</b>." % (tot, "value is" if tot % 2 else "two values average to", dn(md)), f=dn)
    if k == "outlier":
        base = sorted(R.randint(20, 40) for _ in range(6))
        o = R.randint(90, 150)
        q = ("The data set %s contains an outlier, %d. If the outlier is removed, how will the mean and the median change?" % (", ".join(map(str, base + [o])), o))
        ans = "The mean will decrease more than the median"
        return mcq(q, ans, ["The median will decrease more than the mean", "The mean and median will both stay the same", "The mean will increase and the median will decrease"],
                   "The mean uses every value, so removing a very large value pulls it down a lot (%s to %s). The median moves only a little (%s to %s). <b>%s</b>." % (
                       dn(mean(base + [o])), dn(mean(base)), dn(median(base + [o])), dn(median(base)), ans))
    if k == "sd":
        c = R.randint(20, 60)
        tight = [c + d for d in (-2, -1, 0, 0, 1, 2)]
        spread = [c + d for d in (-15, -8, 0, 0, 8, 15)]
        R.shuffle(tight)
        R.shuffle(spread)
        nA, nB = R.sample(NM, 2)
        swap = R.random() < 0.5
        A, B = (spread, tight) if swap else (tight, spread)
        q = ("The scores of two players in six games are shown.<br>%s: %s<br>%s: %s<br>Which statement about the standard deviations of the scores is true?" % (
            nA, ", ".join(map(str, A)), nB, ", ".join(map(str, B))))
        big = nA if swap else nB
        small = nB if swap else nA
        ans = "%s's scores have the greater standard deviation" % big
        return mcq(q, ans, ["%s's scores have the greater standard deviation" % small, "The standard deviations are equal", "The standard deviations cannot be compared because the means are equal"],
                   "Both players have a mean of %d, but %s's scores are spread much farther from it, so <b>%s</b>." % (c, big, ans.lower().replace(big.lower(), big)))
    # groups: combined mean
    n1, n2 = R.randint(10, 30), R.randint(10, 30)
    m1, m2 = R.randint(60, 95), R.randint(60, 95)
    if m1 == m2:
        return None
    cm = F(n1 * m1 + n2 * m2, n1 + n2)
    return QN(rq("In one class, %d students had a mean score of %d. In another class, %d students had a mean score of %d. What is the mean score of all %d students?" % (
        n1, m1, n2, m2, n1 + n2), cm), cm, [F(m1 + m2, 2), F(n1 * m2 + n2 * m1, n1 + n2), F(m1 + m2, 2) + 1],
        "Total points: %d × %d + %d × %d = %d. Divide by %d: <b>%s</b>. (Not the average of %d and %d, because the classes are different sizes.)" % (
            n1, m1, n2, m2, n1 * m1 + n2 * m2, n1 + n2, dn(cm), m1, m2), f=dn)


def one_variable_data(G):
    sets = G.sets([(1, data1)])
    body = lesson(
        "<p>The <b>mean</b> is the total divided by the number of values; the <b>median</b> is the middle value in order; the <b>range</b> is greatest minus least. "
        "Work with totals: mean × count = total. The <b>standard deviation</b> measures how far the values are spread from the mean — you only need to compare it, never calculate it.</p>"
        "<p>An outlier pulls the mean toward it much more than the median.</p>",
        [("Mean 80 on 4 tests, then 90", ["320 + 90 = 410", "410 ÷ 5"], "82"),
         ("2, 9, 4, 7, 5, 8", ["2, 4, 5, 7, 8, 9", "(5 + 7) ÷ 2"], "median 6"),
         ("Remove 140 from 30, 32, 35, 36, 140", ["the mean drops a lot"], "mean changes more")],
        ["Finding the middle value without putting the data in order first.",
         "Averaging two class means when the classes are different sizes.",
         "Thinking a bigger mean means a bigger standard deviation."])
    return dict(short="One-Variable Data", title="SAT Math: One-Variable Data, Center and Spread",
                meta="SAT Math practice: 1000 questions on mean, median, range, frequency tables, outliers and standard deviation, with every answer explained.",
                kb="Work with totals: mean × count = total",
                ks="Median is the middle value in order. Outliers move the mean more than the median. Standard deviation shows how spread out the data are.",
                std="Analyze and interpret one-variable data, including measures of center and spread, distributions and the effect of outliers",
                body=body, sets=sets,
                faq=[("Do I need to calculate standard deviation on the SAT?", "No. You only compare which data set is more spread out."),
                     ("How do I find a missing value from the mean?", "Multiply the mean by the number of values to get the total, then subtract the known values."),
                     ("Which is affected more by an outlier, the mean or the median?", "The mean, because it uses every value.")])


# ============================================================ 12. two-variable data: models and scatterplots
FITS = [("the number of hours studied", "the test score", "the hours studied", "the test score", "points", 4, 55, (1, 10), "hour", "students"),
        ("the age of a car, in years", "the car's value, in thousands of dollars", "the car's age", "the car's value", "thousand dollars", -2, 30, (1, 10), "year", "cars"),
        ("the outside temperature, in °F", "the number of iced drinks sold", "the temperature", "the number of iced drinks sold", "drinks", 3, -100, (60, 95), "degree", "days"),
        ("the number of employees at a store", "the store's weekly sales, in thousands of dollars", "the number of employees", "the weekly sales total", "thousand dollars", 5, 12, (2, 20), "employee", "stores"),
        ("the height of a tree, in feet", "the width of the tree's trunk, in inches", "the tree's height", "the trunk width", "inches", F(1, 2), 2, (10, 60), "foot", "trees"),
        ("the number of minutes a runner trains each day", "the runner's race time, in minutes", "the daily training time", "the race time", "minutes", F(-1, 10), 30, (20, 90), "minute", "runners")]


def two_var(R, lv):
    k = pick(R, TIER(lv, ("predict", "slope"), ("predict", "slope", "resid", "plot"), ("resid", "model", "plot", "intercept"), ("model", "resid", "plot", "intercept", "predict")))
    if k in ("predict", "slope", "resid", "intercept"):
        xn, yn, xs_, ys_, yu, m0, b0, (lo, hi), per, grp = R.choice(FITS)
        if k == "intercept" and b0 < 0:
            return None
        m = m0 * F(R.choice((8, 9, 10, 11, 12)), 10)
        b = b0 + R.randint(-5, 5)
        line = "%s = %s%s %s %s" % (Y, (MI if m < 0 else "") + D(abs(m)) if abs(m) != 1 else (MI if m < 0 else ""), X, "+" if b > 0 else MI, N(abs(b)))
        intro = "A scatterplot shows %s, %s, and %s, %s, for a group of %s. The line of best fit is %s. " % (xn, X, yn, Y, grp, line)
        x0 = R.randint(lo, hi)
        if k == "predict":
            return QN(intro + "Based on the line of best fit, what is the predicted value of %s when %s = %d?" % (Y, X, x0), m * x0 + b, [m * x0, m + x0 + b, F(x0 - b, m) if m else None],
                      "Put %s = %d into the line: %s(%d) + %s = <b>%s</b>." % (X, x0, N(m, True), x0, P(b), dn(m * x0 + b)), f=dn)
        if k == "slope":
            word = "increase" if m > 0 else "decrease"
            Ys = ys_[0].upper() + ys_[1:]
            ans = "%s is predicted to %s by %s %s for each additional %s" % (Ys, word, dn(abs(m)), yu, per)
            wr = ["%s is predicted to %s by %s %s for each additional %s" % (Ys, word, dn(abs(b)), yu, per),
                  "%s is predicted to be %s when %s is 0" % (Ys, dn(m), xs_),
                  "%s is predicted to %s by %s %s for each additional %s" % (Ys, "decrease" if m > 0 else "increase", dn(abs(m)), yu, per)]
            return mcq(intro + "Which is the best interpretation of the slope of the line of best fit?", ans, wr,
                       "The slope %s is the predicted change in %s for each increase of 1 in %s: <b>%s</b>." % (dn(m), Y, X, ans.lower()[0] + ans[1:]))
        if k == "intercept":
            ans = "The predicted value of %s when %s is 0" % (ys_, xs_)
            wr = ["The predicted change in %s for each additional %s" % (ys_, per), "The greatest value of %s in the data" % ys_,
                  "The value of %s needed for %s to be 0" % (xs_, ys_)]
            return mcq(intro + "What does the number %s represent in the equation of the line of best fit?" % N(b), ans, wr,
                       "%s is the %s-intercept: <b>%s</b>." % (N(b), Y, ans.lower()))
        actual = m * x0 + b + R.choice((-1, 1)) * R.randint(2, 12)
        return QN(intro + "One data point is (%d, %s). What is the residual for this point (actual minus predicted)?" % (x0, dn(actual)), actual - (m * x0 + b),
                  [(m * x0 + b) - actual, actual, m * x0 + b], "Predicted: %s. Residual = actual − predicted = %s − %s = <b>%s</b>." % (
                      dn(m * x0 + b), dn(actual), dn(m * x0 + b), dn(actual - (m * x0 + b))), f=dn)
    if k == "model":
        lin_ = R.random() < 0.5
        a = R.randint(2, 20)
        if lin_:
            d = R.randint(2, 15)
            ys = [a + d * i for i in range(5)]
            ans = "Linear, because %s increases by %d for each increase of 1 in %s" % (Y, d, X)
            wr = ["Exponential, because %s increases by %d for each increase of 1 in %s" % (Y, d, X), "Exponential, because %s is multiplied by the same number each time" % Y,
                  "Linear, because %s is multiplied by %d each time" % (Y, d)]
        else:
            r = R.choice((2, 3))
            ys = [a * r ** i for i in range(5)]
            ans = "Exponential, because %s is multiplied by %d for each increase of 1 in %s" % (Y, r, X)
            wr = ["Linear, because %s is multiplied by %d each time" % (Y, r), "Linear, because %s increases by the same amount each time" % Y,
                  "Exponential, because %s increases by %d each time" % (Y, ys[1] - ys[0])]
        t = tbl([X] + [str(i) for i in range(5)], [[Y] + [com(y) for y in ys]])
        return mcq("Which type of model best fits the data in the table, and why?%s" % t, ans, wr,
                   "Check the differences and the ratios. %s" % ("The differences are all %d, so the model is linear." % ys[1:][0] if False else
                                                                ("The differences are all the same, so the model is <b>linear</b>." if lin_ else "Each value is %d times the one before, so the model is <b>exponential</b>." % (ys[1] // ys[0]))))
    # plot: read a scatterplot with a best-fit line
    m = F(R.choice((1, 2, 3, 4, 5)), R.choice((1, 2)))
    b = R.randint(1, 6)
    xs = list(range(1, 11))
    pts = []
    for x in xs:
        y = m * x + b + F(R.randint(-4, 4), 2)
        if y < 0:
            y = F(0)
        pts.append((x, y))
    ymax = int(m * 10 + b + 4)
    ymax += (-ymax) % 5
    pic = grid_plot(10, ymax, pts=pts, lines=[(0, b, 10, m * 10 + b)], label="scatterplot with a line of best fit", ystep=5 if ymax <= 40 else 10)
    x0 = R.randint(2, 9)
    pred = m * x0 + b
    return QN("<div class='qfig'>%s</div>The scatterplot shows data and a line of best fit, which passes through (0, %d) and (10, %s). What value of %s does the line of best fit predict when %s = %d?" % (
        pic, b, dn(m * 10 + b), Y, X, x0), pred, [pts[x0 - 1][1] if pts[x0 - 1][1] != pred else None, m * x0, pred + 5, pred - 3],
        "The slope is (%s − %d) ÷ 10 = %s, so the line is %s = %s. At %s = %d: <b>%s</b>." % (dn(m * 10 + b), b, dn(m), Y, E((m, X), (b, "")), X, x0, dn(pred)), f=dn)


def two_variable_data(G):
    sets = G.sets([(1, two_var)])
    body = lesson(
        "<p>A <b>line of best fit</b> %s = %s%s + %s models the trend in a scatterplot. Use it to <b>predict</b> by putting in %s. "
        "The slope is the predicted change in %s for each increase of 1 in %s; the intercept is the predicted %s when %s = 0.</p>"
        "<p>A <b>residual</b> is actual − predicted. If the values go up by the same amount each step, the data are linear; if they are multiplied by the same number, exponential.</p>" % (
            Y, v("m"), X, v("b"), X, Y, X, Y, X),
        [("Line %s = 4%s + 55, %s = 6" % (Y, X, X), ["4(6) + 55"], "79"),
         ("Point (6, 85), predicted 79", ["85 − 79"], "residual 6"),
         ("3, 6, 12, 24", ["× 2 each time"], "exponential")],
        ["Mixing up actual − predicted and predicted − actual for a residual.",
         "Interpreting the slope as a total instead of a change per unit.",
         "Calling data exponential just because they grow quickly."])
    return dict(short="Two-Variable Data and Scatterplots", title="SAT Math: Two-Variable Data, Models and Scatterplots",
                meta="SAT Math practice: 1000 questions on scatterplots, lines of best fit, predictions, residuals and choosing linear or exponential models.",
                kb="The line of best fit predicts, the slope is the rate",
                ks="Put x into the line to predict y. Slope = change in y per unit of x. Residual = actual − predicted. Equal steps: linear; equal ratios: exponential.",
                std="Fit and interpret linear and nonlinear models of two-variable data, including predictions, slope, intercept and residuals",
                body=body, sets=sets,
                faq=[("What is a residual?", "The actual y-value minus the y-value predicted by the model. A positive residual means the point is above the line."),
                     ("How do I know if data are exponential?", "Divide each y-value by the one before. If the ratio is constant, the data are exponential."),
                     ("Can I use a line of best fit far outside the data?", "It is risky. Predictions are most reliable within the range of the data.")])


# ============================================================ 13. probability and conditional probability
TW = [("grade", ("9th grade", "10th grade"), "plan", ("Biology", "Chemistry", "Physics")),
      ("pet", ("Dog owner", "Cat owner"), "lives in", ("City", "Suburb", "Country")),
      ("shirt", ("Small", "Large"), "color", ("Red", "Blue", "Green")),
      ("lunch", ("Brings lunch", "Buys lunch"), "grade", ("Grade 9", "Grade 10", "Grade 11"))]


def prob(R, lv):
    k = pick(R, TIER(lv, ("simple", "compl", "table"), ("table", "cond", "simple", "indep"), ("cond", "cond2", "table", "expected", "indep"), ("cond", "cond2", "expected", "table")))
    if k in ("simple", "compl"):
        cols = R.sample(("red", "blue", "green", "yellow", "white"), 3)
        ns = [R.randint(2, 15) for _ in cols]
        tot = sum(ns)
        i = R.randrange(3)
        if k == "simple":
            return QN("A bag contains %s. One marble is chosen at random. What is the probability that it is %s?" % (
                ", ".join("%d %s" % (n, c) for n, c in zip(ns[:-1], cols[:-1])) + " and %d %s marbles" % (ns[-1], cols[-1]), cols[i]), F(ns[i], tot),
                [F(ns[i], tot - ns[i]), F(1, 3), F(tot - ns[i], tot)], "There are %d marbles and %d are %s: <b>%s</b>." % (tot, ns[i], cols[i], N(F(ns[i], tot))))
        return QN("A bag contains %s. One marble is chosen at random. What is the probability that it is <b>not</b> %s?" % (
            ", ".join("%d %s" % (n, c) for n, c in zip(ns[:-1], cols[:-1])) + " and %d %s marbles" % (ns[-1], cols[-1]), cols[i]), F(tot - ns[i], tot),
            [F(ns[i], tot), F(tot - ns[i], ns[i]), F(2, 3)], "%d of the %d marbles are not %s: <b>%s</b>." % (tot - ns[i], tot, cols[i], N(F(tot - ns[i], tot))))
    if k in ("table", "cond", "cond2"):
        rn, rows, cn, cols = R.choice(TW)
        M = [[R.randint(4, 40) for _ in cols] for _ in rows]
        rt = [sum(r) for r in M]
        ct = [sum(M[i][j] for i in range(2)) for j in range(len(cols))]
        tot = sum(rt)
        t = tbl([""] + list(cols) + ["Total"], [[rows[i]] + [str(x) for x in M[i]] + [str(rt[i])] for i in range(2)] + [["Total"] + [str(c) for c in ct] + [str(tot)]])
        i, j = R.randrange(2), R.randrange(len(cols))
        who = {"grade": "students", "pet": "pet owners", "shirt": "shirts", "lunch": "students"}[rn]
        intro = "The table shows data about %d %s.%s" % (tot, who, t)
        if k == "table":
            return QN(intro + "If one of these %s is chosen at random, what is the probability that it is in the %s row and the %s column?" % (who, rows[i], cols[j]),
                      F(M[i][j], tot), [F(M[i][j], rt[i]), F(M[i][j], ct[j]), F(rt[i], tot)], "%d of the %d %s: <b>%s</b>." % (M[i][j], tot, who, N(F(M[i][j], tot))))
        if k == "cond":
            return QN(intro + "One of the %s in the %s row is chosen at random. What is the probability that it is also in the %s column?" % (who, rows[i], cols[j]),
                      F(M[i][j], rt[i]), [F(M[i][j], tot), F(M[i][j], ct[j]), F(ct[j], tot)], "Only the %s row counts: %d out of %d = <b>%s</b>." % (rows[i], M[i][j], rt[i], N(F(M[i][j], rt[i]))))
        return QN(intro + "One of the %s in the %s column is chosen at random. What is the probability that it is in the %s row?" % (who, cols[j], rows[i]),
                  F(M[i][j], ct[j]), [F(M[i][j], rt[i]), F(M[i][j], tot), F(rt[i], tot)], "Only the %s column counts: %d out of %d = <b>%s</b>." % (cols[j], M[i][j], ct[j], N(F(M[i][j], ct[j]))))
    if k == "indep":
        p, q2 = F(R.randint(1, 5), 6), F(R.randint(1, 9), 10)
        return QN("Two events are independent. The probability of the first is %s and the probability of the second is %s. What is the probability that both happen?" % (
            N(p), N(q2, True)), p * q2, [p + q2 if p + q2 < 1 else None, (p + q2) / 2, 1 - p * q2], "For independent events, multiply: %s × %s = <b>%s</b>." % (N(p), N(q2, True), N(p * q2)))
    p = F(R.randint(1, 19), 20)
    n = R.choice((200, 300, 400, 500, 1000, 1200, 800))
    return QN("At a factory, the probability that a randomly chosen part is defective is %s. About how many defective parts are expected in a batch of %s parts?" % (D(p), com(n)),
              p * n, [n * (1 - p), p * 100, n // 20], "Expected number = probability × total = %s × %s = <b>%s</b>." % (D(p), com(n), dn(p * n)), f=dn)


def probability(G):
    sets = G.sets([(1, prob)])
    body = lesson(
        "<p>Probability = favorable outcomes ÷ possible outcomes. In a two-way table, the key is the <b>denominator</b>: "
        "&quot;chosen at random from all&quot; uses the grand total; &quot;given that&quot; or &quot;one of the people in this row&quot; uses only that row or column total.</p>"
        "<p>For independent events multiply the probabilities. The expected number = probability × number of trials.</p>",
        [("12 of 40 in the Dog row choose City", ["denominator = row total 40"], "12/40 = 3/10"),
         ("P(not red), 6 red of 20", ["14 of 20"], "7/10"),
         ("P = 0.03, 500 parts", ["0.03 × 500"], "15 expected")],
        ["Dividing by the grand total when the question says one person from a particular group.",
         "Adding probabilities of independent events instead of multiplying.",
         "Mixing up the row total and the column total."])
    return dict(short="Probability and Conditional Probability", title="SAT Math: Probability and Conditional Probability",
                meta="SAT Math practice: 1000 questions on probability, two-way tables, conditional probability, independent events and expected values, with explanations.",
                kb="Choose the right denominator",
                ks="From all → divide by the grand total. Given a group → divide by that group's total. Independent events multiply.",
                std="Use two-way tables and other representations to find probabilities and conditional probabilities",
                body=body, sets=sets,
                faq=[("What is conditional probability on the SAT?", "The probability within a group, such as the probability that a student takes Chemistry given that the student is in 10th grade."),
                     ("How do I read a two-way table question?", "Find the group named in the question first; its total is the denominator."),
                     ("Should I simplify the fraction?", "Usually the choices are simplified, so reduce your fraction to compare.")])


# ============================================================ 14. inference from sample statistics and margin of error
SURV = [("students at a high school", "the school", "would join a robotics club"), ("residents of a city", "the city", "use public transportation at least once a week"),
        ("voters in a county", "the county", "support a new park"), ("customers of a store", "the store", "prefer to shop online"),
        ("employees of a company", "the company", "want a four-day workweek"), ("adults in a town", "the town", "own an electric bike"),
        ("members of a library", "the library", "read e-books")]


def infer(R, lv):
    k = pick(R, TIER(lv, ("estimate", "interval"), ("estimate", "interval", "plausible", "size"), ("plausible", "size", "pop", "interval", "estimate"),
                     ("pop", "plausible", "size", "interval")))
    pop, the, act = R.choice(SURV)
    allp = pop.split(" ")[0] + " " + " ".join(pop.split(" ")[1:2]) + " " + the
    n = R.choice((100, 120, 150, 200, 250, 300, 400, 500, 600, 800))
    yes = R.randint(int(n * 0.1), int(n * 0.8))
    N0 = R.choice((1200, 2400, 3000, 5000, 8000, 12000, 15000, 20000, 25000, 40000))
    if k == "estimate":
        est = F(yes, n) * N0
        return QN("A random sample of %d %s was surveyed, and %d said they %s. There are %s %s in all. Based on the sample, about how many of them %s?" % (
            n, pop, yes, act, com(N0), allp, act), est, [yes, F(n - yes, n) * N0, F(yes, N0) * n * 1000 if False else est / 2],
            "The sample proportion is %d ÷ %d = %s. Estimate: %s × %s ≈ <b>%s</b>." % (yes, n, R2(F(yes, n), 3), R2(F(yes, n), 3), com(N0), com(round(est))), f=lambda z: com(round(z)))
    m = F(R.randint(20, 80), 10)
    moe = F(R.choice((3, 4, 5, 6, 8, 10, 12, 15)), 10)
    lo, hi = m - moe, m + moe
    thing = R.choice(("the number of hours of sleep per night", "the number of minutes spent reading per day", "the number of text messages sent per hour",
                      "the number of servings of fruit eaten per day"))
    intro = ("A random sample of %s was used to estimate the mean of %s. The sample mean was %s, with an associated margin of error of %s. " % (
        pop, thing, D(m), D(moe)))
    if k == "interval":
        ans = "Between %s and %s" % (D(lo), D(hi))
        wr = ["Between %s and %s" % (D(m), D(hi)), "Between %s and %s" % (D(lo - moe), D(hi + moe)), "Exactly %s" % D(m)]
        return mcq(intro + "Which is the most appropriate conclusion about the mean for all %s?" % allp, "It is plausible that the mean is %s" % ans.lower(),
                   ["It is plausible that the mean is %s" % w.lower() for w in wr], "The plausible values are the sample mean ± the margin of error: %s − %s to %s + %s, so <b>between %s and %s</b>." % (
                       D(m), D(moe), D(m), D(moe), D(lo), D(hi)))
    if k == "plausible":
        inside = lo + F(R.randint(1, int(2 * moe * 10) - 1), 10)
        outs = [lo - F(R.randint(1, 10), 10), hi + F(R.randint(1, 10), 10), hi + moe + F(R.randint(1, 5), 10)]
        return mcq(intro + "Which value is a plausible value for the mean for all %s?" % allp, D(inside), [D(o) for o in outs if o > 0] + [D(lo - moe)],
                   "Plausible values lie from %s to %s. Only <b>%s</b> is in that interval." % (D(lo), D(hi), D(inside)))
    if k == "size":
        ans = "Use a larger random sample"
        return mcq(intro + "A second study wants a smaller margin of error. Which change is most likely to give one?", ans,
                   ["Use a smaller random sample", "Survey only people who volunteer", "Report the sample mean to more decimal places"],
                   "Larger random samples give smaller margins of error. <b>%s</b>." % ans)
    # pop: generalize only to the population sampled
    place = R.choice(("one high school", "one neighborhood", "one gym", "one college"))
    ans = "Only the population of %s from which the sample was chosen" % {"one high school": "students at that school", "one neighborhood": "residents of that neighborhood",
                                                                            "one gym": "members of that gym", "one college": "students at that college"}[place]
    return mcq("Researchers chose %d people at random from %s and found that %d%% %s. To which group can the results most appropriately be generalized?" % (
        n, place, R.randint(20, 80), act), ans, ["All people in the country", "Only the %d people who were surveyed" % n, "All people of the same age in the state"],
        "A random sample represents the population it was drawn from, and no larger group. <b>%s</b>." % ans)


def inference(G):
    sets = G.sets([(1, infer)])
    body = lesson(
        "<p>A <b>random sample</b> lets you estimate a value for the whole population it came from: multiply the sample proportion by the population size. "
        "A <b>margin of error</b> gives a range of plausible values: estimate ± margin.</p>"
        "<p>Larger random samples give smaller margins of error. Results apply only to the population that was sampled.</p>",
        [("45 of 150 say yes; 6,000 people", ["0.3 × 6,000"], "about 1,800"),
         ("Mean 6.4, margin 0.5", ["6.4 ± 0.5"], "5.9 to 6.9"),
         ("Want a smaller margin", ["more people"], "larger sample")],
        ["Saying the population mean is exactly the sample mean.",
         "Applying results from one school to the whole country.",
         "Thinking a smaller sample gives a more precise estimate."])
    return dict(short="Inference from Sample Statistics", title="SAT Math: Inference from Sample Statistics and Margin of Error",
                meta="SAT Math practice: 1000 questions on using random samples to estimate populations, margins of error, plausible values and sample size.",
                kb="Estimate ± margin of error gives the plausible range",
                ks="Scale a random sample's proportion up to the population. Plausible values are within the margin of error. Bigger samples, smaller margins.",
                std="Use sample statistics and margins of error to make inferences about population parameters",
                body=body, sets=sets,
                faq=[("What does a margin of error mean?", "It gives a range around the sample value in which the true population value plausibly lies."),
                     ("How can a study reduce its margin of error?", "By using a larger random sample."),
                     ("Can I generalize a survey of one school to all teenagers?", "No. The results apply only to the population the sample was drawn from.")])


# ============================================================ 15. evaluating statistical claims
TOPICS = [("using a new study app", "raises test scores", "had higher test scores", "students", "higher test scores"),
          ("taking a daily walk", "improves sleep quality", "reported better sleep", "adults", "better sleep"),
          ("taking a vitamin supplement", "reduces the number of colds", "had fewer colds", "adults", "fewer colds"),
          ("listening to music while working", "increases productivity", "were more productive", "office workers", "higher productivity"),
          ("joining a reading program", "increases reading speed", "read faster", "students", "faster reading"),
          ("doing a stretching routine", "reduces back pain", "reported less back pain", "adults", "less back pain"),
          ("eating breakfast at school", "improves attention in class", "paid more attention in class", "students", "more attention in class"),
          ("using a meditation app", "lowers stress", "reported lower stress", "employees", "lower stress"),
          ("training with a heart-rate monitor", "improves race times", "ran faster", "runners", "faster race times"),
          ("playing a math game each day", "improves math skills", "scored higher on a math test", "students", "higher math scores")]


def claims(R, lv):
    k = pick(R, TIER(lv, ("exp_cause", "obs"), ("exp_cause", "obs", "volunteer", "pop"), ("exp_cause", "obs", "volunteer", "pop", "both"), ("both", "obs", "volunteer", "pop")))
    trt, eff, obs, who, res = R.choice(TOPICS)
    n = R.choice((50, 80, 100, 120, 150, 200, 240, 300, 400))
    place = R.choice(("a large city", "a state", "a school district", "a county"))
    there = place.replace("a ", "the ", 1)
    T = trt[0].upper() + trt[1:]
    if k == "exp_cause":
        q = ("Researchers selected %d %s at random from %s. They randomly assigned half of them to start %s and the other half not to. The group that started %s %s. "
             "Which conclusion is best supported?" % (n, who, place, trt, trt, obs))
        ans = "%s %s for %s in %s" % (T, eff, who, there)
        wr = ["%s %s for all %s everywhere" % (T, eff, who), "%s is related to %s, but no cause can be concluded" % (T, res),
              "The results apply only to the %d %s in the study" % (n, who)]
        return mcq(q, ans, wr, "Random assignment allows a cause-and-effect conclusion, and random selection from %s allows the result to apply to %s in %s. <b>%s</b>." % (
            place, who, there, ans))
    if k == "obs":
        q = ("A survey of %d randomly selected %s in %s found that those who were already %s %s than those who were not. Which conclusion is best supported?" % (
            n, who, place, trt, obs.replace("had ", "had ").replace(" faster", " faster") if False else obs))
        q = ("A survey of %d randomly selected %s in %s compared people who were already %s with people who were not. Those who were %s %s. Which conclusion is best supported?" % (
            n, who, place, trt, trt, obs))
        ans = "Among %s in %s, %s is associated with %s" % (who, there, trt, res)
        wr = ["%s %s for %s in %s" % (T, eff, who, there), "%s %s for all %s" % (T, eff, who), "%s has no relationship with %s" % (T, res)]
        return mcq(q, ans, wr, "The %s chose for themselves (no random assignment), so this is an observational study: it shows an association, not cause. <b>%s</b>." % (who, ans))
    if k == "volunteer":
        site = R.choice(("a website", "a fitness magazine", "a social media page", "a radio show"))
        q = ("To estimate the percent of %s in %s who are %s, a researcher posted a survey on %s. Of the %d people who chose to respond, %d%% said they are. "
             "Why might this estimate be unreliable?" % (who, place, trt, site, n, R.randint(30, 85)))
        ans = "The people who chose to respond may not represent all %s in %s" % (who, there)
        wr = ["The sample size of %d is too large" % n, "The percent should have been rounded to the nearest 10", "Surveys can never be used to estimate a percent"]
        return mcq(q, ans, wr, "A volunteer (self-selected) sample is likely biased: people who respond may differ from those who do not. <b>%s</b>." % ans)
    if k == "pop":
        sub = R.choice(("one school", "one office", "one neighborhood", "one sports club"))
        q = ("Researchers randomly assigned %d %s from %s either to start %s or not to. The group that started %s %s. To which group can the result most appropriately be applied?" % (
            n, who, sub, trt, trt, obs))
        ans = "Only %s similar to those in the study at %s" % (who, sub.replace("one ", "that "))
        wr = ["All %s in the country" % who, "All people of any age", "No one, because the groups were chosen at random"]
        return mcq(q, ans, wr, "Random assignment supports cause and effect, but the participants were not randomly selected from a larger population, so the result applies only to %s like those at %s. <b>%s</b>." % (
            who, sub.replace("one ", "that "), ans))
    q = "Which study design would best show that %s %s for %s in %s?" % (trt, eff, who, place)
    ans = "Select %s at random from %s and randomly assign them to start %s or not" % (who, there, trt)
    wr = ["Ask %s who are already %s whether they have %s" % (who, trt, res), "Compare %s who choose to start %s with those who do not" % (who, trt),
          "Randomly assign %s who volunteer online to start %s or not" % (who, trt)]
    return mcq(q, ans, wr, "To show cause, you need random assignment; to apply it to %s in %s, you need random selection from that group. <b>%s</b>." % (who, there, ans))


def evaluating_claims(G):
    sets = G.sets([(1, claims)])
    body = lesson(
        "<p>Ask two questions. <b>Were the subjects randomly assigned to groups?</b> If yes, the study can show cause and effect; if not (an observational study), only an association. "
        "<b>Were the subjects randomly selected from a population?</b> If yes, the results can be applied to that population, and only that one.</p>"
        "<p>Volunteer (self-selected) samples are usually biased.</p>",
        [("Random selection and random assignment", ["cause", "population"], "cause for that population"),
         ("People chose whether to use it", ["observational"], "association only"),
         ("Online volunteers", ["self-selected"], "likely biased")],
        ["Concluding cause from an observational study.",
         "Applying results to a larger group than the one sampled.",
         "Thinking a large volunteer sample removes bias."])
    return dict(short="Evaluating Statistical Claims", title="SAT Math: Evaluating Statistical Claims (Studies and Experiments)",
                meta="SAT Math practice: 1000 questions on observational studies and experiments, random sampling, random assignment, bias and what conclusions a study supports.",
                kb="Random assignment shows cause; random sampling generalizes",
                ks="No random assignment means association only. Results apply only to the population randomly sampled. Volunteer samples are biased.",
                std="Evaluate statistical claims and conclusions from observational studies, experiments and surveys",
                body=body, sets=sets,
                faq=[("What is the difference between random sampling and random assignment?", "Random sampling chooses who is in the study; random assignment decides who gets the treatment."),
                     ("Can a survey show cause and effect?", "No. Without random assignment to treatments, a survey shows only association."),
                     ("Why are volunteer samples a problem?", "People who choose to respond often have stronger opinions or different habits than everyone else.")])


UNITS = [("ratios-rates-proportions-and-units", 9, ratios, PSD, "Ratios, rates, proportional relationships, and units"),
         ("percentages", 10, percentages, PSD, "Percentages"),
         ("one-variable-data", 11, one_variable_data, PSD, "One-variable data: distributions and measures of center and spread"),
         ("two-variable-data-and-scatterplots", 12, two_variable_data, PSD, "Two-variable data: models and scatterplots"),
         ("probability-and-conditional-probability", 13, probability, PSD, "Probability and conditional probability"),
         ("inference-from-sample-statistics", 14, inference, PSD, "Inference from sample statistics and margin of error"),
         ("evaluating-statistical-claims", 15, evaluating_claims, PSD, "Evaluating statistical claims: observational studies and experiments")]
