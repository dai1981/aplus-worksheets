# -*- coding: utf-8 -*-
"""Own question makers for the ASVAB practice (us_adult.py asvab): Arithmetic Reasoning word problems, Electronics
Information, Auto Information, Shop Information and Mechanical Comprehension.
maker(R, lv) -> {"q", "c", "a", "e"} or None; lv 0 = starter, 1 = test level.
Word problems vary their wording and setting, so the same stem does not repeat."""
from fractions import Fraction as F
from us_ap_own import item, num

NAMES = ["Ava", "Ben", "Carla", "Dev", "Elena", "Felix", "Grace", "Hugo", "Iris", "Jamal", "Kim", "Luis", "Maya", "Noah",
         "Olivia", "Pedro", "Quinn", "Rosa", "Sam", "Tara", "Victor", "Wendy", "Yusuf", "Zoe"]


def money(x):
    if abs(x - round(x)) < 1e-9:
        return "${:,}".format(int(round(x)))
    return "${:,.2f}".format(x)


def mq(q, v, wrongs, e):
    a = money(v)
    return item(q, a, [money(w) for w in wrongs if w is not None and w > 0 and money(w) != a], e)


def uq(q, v, wrongs, unit, e):
    a = "%s %s" % (num(v, 6), unit)
    return item(q, a, ["%s %s" % (num(w, 6), unit) for w in wrongs if w is not None and w > 0 and num(w, 6) != num(v, 6)], e)


# ------------------------------------------------------------------ arithmetic reasoning
ITEMS = [("jacket", 40, 160), ("pair of boots", 50, 180), ("lamp", 20, 90), ("bicycle", 120, 600), ("drill", 40, 200),
         ("tent", 60, 300), ("coffee maker", 30, 150), ("desk chair", 60, 260), ("guitar", 100, 500), ("backpack", 20, 90),
         ("set of tires", 200, 800), ("phone case", 10, 40), ("microwave", 60, 240), ("toolbox", 25, 120)]
STORES = ["a hardware store", "a sporting goods store", "an online shop", "a department store", "a base exchange", "an outlet store"]


def ar_percent(R, lv):
    nm = R.choice(NAMES)
    it, lo, hi = R.choice(ITEMS)
    p = R.randrange(lo, hi + 1, 5)
    st = R.choice(STORES)
    k = R.randrange(6)
    if k == 0:
        d = R.choice([10, 15, 20, 25, 30, 40, 50])
        s = p * (100 - d) / 100
        return mq("At %s, a %s that normally costs %s is on sale for %d%% off. What is the sale price?" % (st, it, money(p), d), s,
                  [p * d / 100, p - d, p * (100 + d) / 100, s - 5],
                  "Discount = %d%% of %s = %s. Sale price = %s − %s = %s." % (d, money(p), money(p * d / 100), money(p), money(p * d / 100), money(s)))
    if k == 1:
        t = R.choice([5, 6, 7, 8])
        s = p * (100 + t) / 100
        return mq("%s buys a %s for %s at %s. Sales tax is %d%%. What is the total cost?" % (nm, it, money(p), st, t), s,
                  [p * t / 100, p + t, p * (100 + 10 * t) / 100, p * (100 - t) / 100],
                  "Tax = %d%% of %s = %s. Total = %s." % (t, money(p), money(p * t / 100), money(s)))
    if k == 2:
        old = p
        new = old + old * R.choice([10, 20, 25, 40, 50]) / 100
        pc = (new - old) / old * 100
        return item("The price of a %s rose from %s to %s. By what percent did the price increase?" % (it, money(old), money(new)),
                    "%s%%" % num(pc), ["%s%%" % num(x) for x in ((new - old) / new * 100, new - old, pc / 2, pc + 10) if x > 0 and num(x) != num(pc)],
                    "Increase = %s. %s ÷ %s = %s%%." % (money(new - old), money(new - old), money(old), num(pc)))
    if k == 3:
        c = R.choice([4, 5, 6, 8, 10, 12])
        sales = R.randrange(20, 120) * 100
        return mq("%s earns a %d%% commission on sales. Last month %s sold %s worth of goods. How much commission did %s earn?"
                  % (nm, c, nm, money(sales), nm), sales * c / 100, [sales * c / 1000, sales * c / 10, sales - sales * c / 100, c * 100],
                  "%d%% of %s = %s." % (c, money(sales), money(sales * c / 100)))
    if k == 4:
        tip = R.choice([15, 18, 20])
        bill = R.randrange(20, 160)
        return mq("A dinner bill is %s. %s wants to leave a %d%% tip. How much is the tip?" % (money(bill), nm, tip), bill * tip / 100,
                  [bill * (100 + tip) / 100, bill * tip / 1000, tip, bill * 10 / 100],
                  "%d%% of %s = %s." % (tip, money(bill), money(bill * tip / 100)))
    part = R.randrange(3, 40)
    whole = part * R.choice([2, 4, 5, 10, 20, 25])
    pc = part / whole * 100
    grp = R.choice(["recruits", "soldiers", "sailors", "students", "employees", "members"])
    return item("Of %d %s in a group, %d passed a fitness test. What percent passed?" % (whole, grp, part), "%s%%" % num(pc),
                ["%s%%" % num(x) for x in (100 - pc, part, pc * 10, whole / part) if x > 0 and num(x) != num(pc)],
                "%d ÷ %d = %s = %s%%." % (part, whole, num(part / whole), num(pc)))


VEH = ["car", "truck", "bus", "convoy", "train", "motorcycle", "van", "cyclist"]


def ar_motion(R, lv):
    k = R.randrange(5)
    v = R.choice(VEH)
    if k == 0:
        s = R.choice([30, 40, 45, 50, 55, 60, 65, 70])
        t = R.choice([1.5, 2, 2.5, 3, 3.5, 4, 5, 6])
        d = s * t
        return uq("A %s travels at %d miles per hour for %s hours. How far does it travel?" % (v, s, num(t)), d, [s + t, d / 2, s / t, d + s], "miles",
                  "Distance = rate × time = %d × %s = %s miles." % (s, num(t), num(d)))
    if k == 1:
        s = R.choice([40, 45, 50, 55, 60, 65, 75])
        t = R.choice([2, 3, 4, 5, 6])
        d = s * t
        return uq("A %s covers %s miles in %d hours. What is its average speed?" % (v, num(d), t), s, [d * t, d - t, s / 2, s + 10], "miles per hour",
                  "Speed = distance ÷ time = %s ÷ %d = %d miles per hour." % (num(d), t, s))
    if k == 2:
        a, b = R.sample([30, 35, 40, 45, 50, 55, 60, 65, 70], 2)
        t = R.choice([2, 3, 4, 5])
        d = (a + b) * t
        return uq("Two %s leave the same place at the same time and drive in opposite directions, one at %d mph and the other at %d mph. "
                  "How far apart are they after %d hours?" % ({"bus": "buses"}.get(v, v + "s") if v not in ("cyclist", "convoy", "train") else "cars", a, b, t), d,
                  [abs(a - b) * t, a * t, (a + b) / t, d / 2], "miles",
                  "They separate at %d + %d = %d mph; %d × %d = %d miles." % (a, b, a + b, a + b, t, d))
    if k == 3:
        d = R.choice([60, 90, 120, 150, 180, 240])
        a, b = R.sample([30, 40, 45, 60, 90], 2)
        avg = 2 * d / (d / a + d / b)
        if abs(avg - round(avg, 1)) > 1e-9:
            return None
        return uq("A %s drives %d miles to a base at %d mph and returns the same way at %d mph. What is the average speed for the whole trip?"
                  % (R.choice(["driver", "courier", "soldier", "nurse"]), d, a, b), avg, [(a + b) / 2, abs(a - b), a * b / 100, avg + 5], "mph",
                  "Total distance %d miles; total time %s + %s = %s hours; average = %d ÷ %s = %s mph."
                  % (2 * d, num(d / a), num(d / b), num(d / a + d / b), 2 * d, num(d / a + d / b), num(avg)))
    a, b = R.sample([2, 3, 4, 5, 6, 8, 10, 12], 2)
    t = F(a * b, a + b)
    who = R.choice([("pipes", "fill a tank"), ("painters", "paint a room"), ("crews", "clear a lot"), ("pumps", "drain a pool"), ("printers", "print an order")])
    def hh(x):
        x = F(x)
        if x.denominator == 1:
            return "%d hours" % x.numerator
        w, r = divmod(x.numerator, x.denominator)
        return ("%d %d/%d hours" % (w, r, x.denominator)) if w else "%d/%d hours" % (r, x.denominator)
    return item("Working alone, one of two %s can %s in %d hours and the other in %d hours. How long does it take them working together?"
                % (who[0], who[1], a, b), hh(t), [hh(F(a + b, 2)), hh(a + b), hh(abs(a - b) or 1), hh(F(a * b, 2) if a * b % 2 == 0 else a * b)],
                "Together they do 1/%d + 1/%d = %s of the job per hour, so the time is %s." % (a, b, F(a + b, a * b), hh(t)))


def ar_number(R, lv):
    k = R.randrange(6)
    nm = R.choice(NAMES)
    if k == 0:
        sc = [R.randrange(70, 99) for _ in range(R.choice([3, 4]))]
        target = R.choice([85, 88, 90])
        need = target * (len(sc) + 1) - sum(sc)
        if not 60 <= need <= 100:
            return None
        return item("%s scored %s on %d tests. What score is needed on the next test to average %d?" % (nm, ", ".join(map(str, sc)), len(sc), target),
                    str(need), [str(x) for x in (target, round(sum(sc) / len(sc)), need - len(sc), min(100, need + 5))],
                    "Total needed = %d × %d = %d. %d − %d = %d." % (target, len(sc) + 1, target * (len(sc) + 1), target * (len(sc) + 1), sum(sc), need))
    if k == 1:
        a, b = R.sample([1, 2, 3, 4, 5, 7], 2)
        tot = (a + b) * R.choice([20, 25, 30, 40, 50, 60, 100])
        nm2 = R.choice([n for n in NAMES if n != nm])
        sh = tot * a / (a + b)
        return mq("%s and %s share %s in the ratio %d:%d. How much does %s get?" % (nm, nm2, money(tot), a, b, nm), sh,
                  [tot * b / (a + b), tot / a, tot / 2, tot * a / b],
                  "There are %d + %d = %d parts; each part is %s; %s gets %d × %s = %s." % (a, b, a + b, money(tot / (a + b)), nm, a, money(tot / (a + b)), money(sh)))
    if k == 2:
        n = R.randrange(3, 4) if lv < 0.5 else R.choice([3, 4, 5])
        s0 = R.randrange(10, 60)
        tot = sum(s0 + i for i in range(n))
        return item("The sum of %d consecutive integers is %d. What is the smallest of them?" % (n, tot), str(s0),
                    [str(x) for x in (s0 + 1, s0 - 1, tot // n, s0 + n - 1)],
                    "Let the smallest be x: %s = %d, so x = %d." % (" + ".join(["x"] + ["(x + %d)" % i for i in range(1, n)]), tot, s0))
    if k == 3:
        a = R.randrange(4, 14)
        m = R.choice([2, 3, 4])
        yrs = R.randrange(2, 10)
        p = a * m
        nm2 = R.choice(["mother", "father", "uncle", "aunt"])
        return item("%s’s %s is %d times as old as %s. %s is %d. How old will the %s be in %d years?" % (nm, nm2, m, nm, nm, a, nm2, yrs),
                    str(p + yrs), [str(x) for x in (p, a * m * yrs, a + yrs, p - yrs)],
                    "Now the %s is %d × %d = %d; in %d years, %d." % (nm2, m, a, p, yrs, p + yrs))
    if k == 4:
        each = R.choice([0.75, 1.25, 1.5, 2.25, 2.5, 3.5, 4.75])
        n = R.randrange(3, 13)
        paid = R.choice([20, 50, 100])
        cost = each * n
        if cost >= paid:
            return None
        th = R.choice(["notebooks", "pens", "batteries", "sandwiches", "bottles of water", "folders"])
        return mq("%s buys %d %s at %s each and pays with a %s bill. How much change is due?" % (nm, n, th, money(each), money(paid)), paid - cost,
                  [cost, paid - each, paid - cost - each, paid - n],
                  "Cost = %d × %s = %s; change = %s − %s = %s." % (n, money(each), money(cost), money(paid), money(cost), money(paid - cost)))
    p = R.randrange(500, 5000, 100)
    r = R.choice([2, 3, 4, 5, 6, 8])
    y = R.choice([2, 3, 4, 5])
    i = p * r * y / 100
    return mq("%s puts %s in an account paying %d%% simple interest per year. How much interest is earned in %d years?" % (nm, money(p), r, y), i,
              [p * r / 100, p + i, p * r * y / 1000, i * 2],
              "I = P × r × t = %s × %s × %d = %s." % (money(p), num(r / 100), y, money(i)))


UNITS = [("feet", "inches", 12), ("yards", "feet", 3), ("gallons", "quarts", 4), ("quarts", "pints", 2), ("pounds", "ounces", 16),
         ("hours", "minutes", 60), ("minutes", "seconds", 60), ("miles", "feet", 5280), ("cups", "fluid ounces", 8), ("tons", "pounds", 2000)]


def ar_measure(R, lv):
    big, small, f = R.choice(UNITS)
    k = R.randrange(3)
    if k == 0:
        n = R.choice([F(1, 2), F(3, 4), 2, 3, F(5, 2), 4, 5, 6, F(3, 2)]) if f != 5280 else R.choice([F(1, 2), 1, 2, 3])
        v = n * f
        if v.denominator != 1 if isinstance(v, F) else False:
            return None
        return uq("How many %s are in %s %s?" % (small, num(float(n)), big), float(v), [float(n) * 10, float(n) * (f / 2), f + float(n), float(n) / f], small,
                  "1 %s = %d %s, so %s × %d = %s." % (big[:-1] if big != "feet" else "foot", f, small, num(float(n)), f, num(float(v))))
    if k == 1:
        n = R.randrange(2, 12)
        r = R.randrange(1, f)
        tot = n * f + r
        return item("Write %d %s in %s and %s." % (tot, small, big, small), "%d %s %d %s" % (n, big if n != 1 else big, r, small),
                    ["%d %s %d %s" % (a, big, b, small) for a, b in ((n + 1, r), (n, f - r), (tot // 10, tot % 10), (n - 1 if n > 1 else n + 2, r + 1 if r + 1 < f else r - 1))],
                    "%d ÷ %d = %d remainder %d." % (tot, f, n, r))
    pieces = R.randrange(3, 9)
    each = R.randrange(4, 20)
    rope = R.choice(["rope", "pipe", "wire", "board", "cable", "hose"])
    tot = pieces * each
    if f != 12:
        return None
    return item("A %s %d feet %d inches long is cut into %d equal pieces. How long is each piece?" % (rope, tot // 12, tot % 12, pieces) if tot % 12 else
                "A %s %d feet long is cut into %d equal pieces. How long is each piece?" % (rope, tot // 12, pieces),
                "%d inches" % each, ["%d inches" % x for x in (each + 2, each * 2, tot // pieces + 12, abs(each - 3) or 1)],
                "%d inches ÷ %d = %d inches." % (tot, pieces, each))


# ------------------------------------------------------------------ electronics information
def ei_ohm(R, lv):
    k = R.randrange(6)
    if k == 0:
        i = R.choice([0.5, 1, 1.5, 2, 2.5, 3, 4, 5])
        r = R.choice([2, 4, 5, 6, 8, 10, 12, 20, 24])
        v = i * r
        return uq("A current of %s amperes flows through a %d-ohm resistor. What is the voltage across it?" % (num(i), r), v,
                  [i / r, r / i, i + r, v * 2], "volts", "V = I × R = %s × %d = %s volts." % (num(i), r, num(v)))
    if k == 1:
        v = R.choice([6, 9, 12, 24, 120, 240])
        r = R.choice([2, 3, 4, 6, 8, 10, 12, 20, 30, 40, 60])
        i = v / r
        if i != round(i, 2):
            return None
        return uq("A %d-volt source is connected to a %d-ohm load. How much current flows?" % (v, r), i, [v * r, r / v, v - r if v > r else r - v, i * 2],
                  "amperes", "I = V ÷ R = %d ÷ %d = %s amperes." % (v, r, num(i)))
    if k == 2:
        v = R.choice([6, 12, 24, 120])
        i = R.choice([0.5, 1, 2, 3, 4, 5, 10])
        p = v * i
        return uq("A device draws %s amperes from a %d-volt supply. How much power does it use?" % (num(i), v), p, [v / i, v + i, p / 2, i * i * v],
                  "watts", "P = V × I = %d × %s = %s watts." % (v, num(i), num(p)))
    if k == 3:
        rs = R.sample([2, 3, 4, 5, 6, 8, 10, 12, 15, 20], R.choice([2, 3]))
        t = sum(rs)
        return uq("Resistors of %s ohms are connected in series. What is the total resistance?" % ", ".join(map(str, rs)), t,
                  [t / len(rs), max(rs), F(1, 1) / sum(F(1, x) for x in rs), t * 2], "ohms",
                  "In series, resistances add: %s = %d ohms." % (" + ".join(map(str, rs)), t))
    if k == 4:
        a, b = R.choice([(2, 2), (3, 6), (4, 4), (6, 12), (10, 10), (4, 12), (12, 24), (20, 30), (6, 6), (10, 40), (8, 24), (20, 20)])
        t = a * b / (a + b)
        return uq("A %d-ohm resistor and a %d-ohm resistor are connected in parallel. What is the total resistance?" % (a, b), t,
                  [a + b, (a + b) / 2, abs(a - b) or a * 2, t * 2], "ohms",
                  "R = (R₁ × R₂) ÷ (R₁ + R₂) = %d ÷ %d = %s ohms." % (a * b, a + b, num(t)))
    p = R.choice([60, 100, 1200, 1500, 500, 2000])
    h = R.choice([2, 4, 5, 8, 10])
    kwh = p * h / 1000
    return uq("A %d-watt appliance runs for %d hours. How much energy does it use?" % (p, h), kwh, [p * h, p / h / 1000, kwh * 10, kwh / 10], "kilowatt-hours",
              "%d W × %d h = %d watt-hours = %s kilowatt-hours." % (p, h, p * h, num(kwh)))


COLORS = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "gray", "white"]


def ei_color(R, lv):
    a, b = R.randrange(1, 10), R.randrange(0, 10)
    m = R.randrange(0, 5 if lv < 0.5 else 7)
    v = (10 * a + b) * 10 ** m
    def oh(x):
        if x >= 1000000:
            return num(x / 1000000) + " MΩ"
        if x >= 1000:
            return num(x / 1000) + " kΩ"
        return num(x) + " Ω"
    wr = [(10 * a + b) * 10 ** (m + 1), (10 * a + b) * 10 ** max(0, m - 1), (10 * b + a) * 10 ** m if b else (10 * a + b + 1) * 10 ** m, (a + b) * 10 ** m]
    return item("A resistor has color bands %s, %s, %s (then a tolerance band). What is its resistance?" % (COLORS[a], COLORS[b], COLORS[m]), oh(v),
                [oh(w) for w in wr if w != v],
                "%s = %d, %s = %d, multiplier %s = ×%s: %d × %s = %s." % (COLORS[a], a, COLORS[b], b, COLORS[m], num(10 ** m), 10 * a + b, num(10 ** m), oh(v)))


EI_FACTS = [
    ("What does a fuse do?", "breaks the circuit when too much current flows", ["stores electric charge", "raises the voltage", "changes AC to DC"]),
    ("What does a capacitor do?", "stores electric charge", ["breaks the circuit when overloaded", "changes AC to DC", "measures current"]),
    ("What does a diode do?", "lets current flow in only one direction", ["stores electric charge", "raises the voltage", "limits current by heating"]),
    ("What does a transformer do?", "raises or lowers AC voltage", ["changes AC to DC", "stores charge", "blocks all current"]),
    ("What does a rectifier do?", "changes alternating current to direct current", ["raises the voltage", "stores charge", "measures resistance"]),
    ("What does a transistor do?", "switches or amplifies an electrical signal", ["stores large amounts of energy", "changes DC to AC", "protects a circuit from lightning"]),
    ("What does a resistor do?", "limits the flow of current", ["stores charge", "lets current flow one way", "raises AC voltage"]),
    ("Which instrument measures current?", "an ammeter", ["a voltmeter", "an ohmmeter", "a wattmeter"]),
    ("Which instrument measures voltage?", "a voltmeter", ["an ammeter", "an ohmmeter", "a hydrometer"]),
    ("Which instrument measures resistance?", "an ohmmeter", ["an ammeter", "a voltmeter", "a tachometer"]),
    ("How is an ammeter connected to measure current?", "in series with the load", ["in parallel with the load", "across the battery only", "with no connection to the circuit"]),
    ("How is a voltmeter connected to measure voltage?", "in parallel with the component", ["in series with the component", "between two fuses", "only to the ground wire"]),
    ("What is the unit of electrical resistance?", "the ohm", ["the ampere", "the volt", "the watt"]),
    ("What is the unit of electric current?", "the ampere", ["the ohm", "the volt", "the farad"]),
    ("What is the unit of capacitance?", "the farad", ["the henry", "the ohm", "the coulomb"]),
    ("What is the unit of inductance?", "the henry", ["the farad", "the tesla", "the hertz"]),
    ("What is the unit of frequency?", "the hertz", ["the henry", "the watt", "the joule"]),
    ("What is the frequency of household AC power in the United States?", "60 hertz", ["50 hertz", "120 hertz", "240 hertz"]),
    ("What is the standard voltage of an ordinary U.S. household outlet?", "about 120 volts", ["about 12 volts", "about 240 volts", "about 480 volts"]),
    ("Which of these is the best conductor of electricity?", "copper", ["rubber", "glass", "dry wood"]),
    ("Which of these is an insulator?", "rubber", ["copper", "aluminum", "silver"]),
    ("In a series circuit, what happens if one bulb burns out?", "all the bulbs go out", ["the other bulbs get brighter", "nothing changes", "only the next bulb goes out"]),
    ("In a parallel circuit, what happens if one bulb burns out?", "the other bulbs stay lit", ["all the bulbs go out", "the fuse blows", "the battery stops working"]),
    ("In a series circuit, which quantity is the same through every part?", "the current", ["the voltage", "the resistance", "the power"]),
    ("In a parallel circuit, which quantity is the same across every branch?", "the voltage", ["the current", "the resistance", "the power"]),
    ("What carries current back to the source in a typical house wiring circuit?", "the neutral wire", ["the ground wire", "the hot wire", "the fuse"]),
    ("What color is the ground wire in standard U.S. house wiring?", "green or bare copper", ["black", "white", "red"]),
    ("What color is the neutral wire in standard U.S. house wiring?", "white", ["black", "green", "red"]),
    ("What does a GFCI outlet protect against?", "electric shock from a ground fault", ["power surges from lightning", "low voltage", "radio interference"]),
    ("What does a circuit breaker do that a fuse cannot?", "it can be reset after it trips", ["it raises the voltage", "it stores charge", "it changes AC to DC"]),
    ("What are the charge carriers in a metal wire?", "electrons", ["protons", "neutrons", "ions of the metal"]),
    ("What happens to the resistance of a wire as it gets longer?", "it increases", ["it decreases", "it stays the same", "it becomes zero"]),
    ("What happens to the resistance of a wire as it gets thicker?", "it decreases", ["it increases", "it stays the same", "it doubles"]),
    ("Which kind of current reverses direction many times a second?", "alternating current", ["direct current", "static current", "pulsed direct current"]),
    ("What kind of current does a flashlight battery supply?", "direct current", ["alternating current", "three-phase current", "static current"]),
    ("What device changes mechanical energy into electrical energy?", "a generator", ["a motor", "a transformer", "a capacitor"]),
    ("What device changes electrical energy into mechanical energy?", "a motor", ["a generator", "a rectifier", "a resistor"]),
    ("What does an LED give off when current flows through it?", "light", ["sound", "magnetism only", "radio waves only"]),
    ("What is a semiconductor commonly made of?", "silicon", ["copper", "rubber", "lead"]),
    ("What does an antenna do?", "sends or receives radio waves", ["stores charge", "raises voltage", "measures current"]),
    ("Which device produces sound from an electrical signal?", "a speaker", ["a microphone", "a resistor", "a diode"]),
    ("Which device changes sound into an electrical signal?", "a microphone", ["a speaker", "a transformer", "a fuse"]),
    ("A step-down transformer has more turns on which coil?", "the primary coil", ["the secondary coil", "both coils equally", "neither coil"]),
    ("What is an open circuit?", "a circuit with a break, so no current flows", ["a circuit with very low resistance", "a circuit with two batteries", "a circuit that carries AC"]),
    ("What is a short circuit?", "a path with almost no resistance, so a very large current flows", ["a circuit with a break in it", "a circuit with one bulb", "a circuit that carries DC"]),
]
SYMBOLS = ["resistor", "capacitor", "battery", "diode", "ground", "switch", "lamp", "fuse"]


def ei_facts(R, lv):
    q, a, w = R.choice(EI_FACTS)
    w = list(w)
    R.shuffle(w)
    return item(q, a, w, "%s Answer: %s." % (q, a))


# ------------------------------------------------------------------ mechanical comprehension
def mc_lever(R, lv):
    k = R.randrange(6)
    if k == 0:
        w = R.choice([60, 80, 100, 120, 150, 200, 240, 300])
        dl = R.choice([1, 2, 3, 4])
        de = R.choice([2, 3, 4, 5, 6, 8])
        if de <= dl:
            return None
        f = w * dl / de
        thing = R.choice(["rock", "crate", "log", "engine block", "barrel"])
        return uq("A %d-pound %s is %d feet from the fulcrum of a lever. How much force must be applied %d feet from the fulcrum on the other side to balance it?"
                  % (w, thing, dl, de), f, [w * de / dl, w - de, w / 2, f * 2], "pounds",
                  "Weight × distance = force × distance: %d × %d = F × %d, so F = %s pounds." % (w, dl, de, num(f)))
    if k == 1:
        n = R.choice([2, 3, 4, 5, 6])
        w = R.choice([100, 120, 150, 200, 240, 300, 360, 400])
        return uq("A load of %d pounds is lifted with a block and tackle that has %d supporting rope segments. About how much effort is needed (ignore friction)?"
                  % (w, n), w / n, [w * n, w - n, w / 2 if n != 2 else w, w], "pounds",
                  "Mechanical advantage = number of supporting ropes = %d; %d ÷ %d = %s pounds." % (n, w, n, num(w / n)))
    if k == 2:
        a, b = R.sample([10, 12, 15, 20, 24, 30, 36, 40, 45, 48, 60], 2)
        rpm = R.choice([60, 90, 120, 180, 240, 300])
        out = rpm * a / b
        if out != round(out, 1):
            return None
        return uq("A driving gear with %d teeth turns at %d rpm and meshes with a gear that has %d teeth. How fast does the second gear turn?" % (a, rpm, b), out,
                  [rpm * b / a, rpm, rpm + a - b if rpm + a - b > 0 else rpm * 2, out * 2], "rpm",
                  "Speed × teeth is the same for both gears: %d × %d = %d × n, so n = %s rpm." % (rpm, a, b, num(out)))
    if k == 3:
        n = R.choice([2, 3, 4, 5, 6, 7])
        d = R.choice(["clockwise", "counterclockwise"])
        o = "counterclockwise" if d == "clockwise" else "clockwise"
        ans = d if n % 2 == 1 else o
        return item("Gears are lined up in a row, each meshing with the next. The first gear turns %s. Which way does gear number %d turn?" % (d, n), ans,
                    [o if ans == d else d, "it does not turn", "it turns back and forth"],
                    "Meshing gears turn in opposite directions, so odd-numbered gears turn like the first and even-numbered gears turn the other way.")
    if k == 4:
        L = R.choice([6, 8, 10, 12, 15, 16, 20, 24])
        h = R.choice([2, 3, 4, 5])
        if L <= h:
            return None
        w = R.choice([120, 150, 180, 200, 240, 300, 400])
        f = w * h / L
        return uq("A %d-pound load is pushed up a ramp %d feet long to a platform %d feet high. Ignoring friction, what force is needed?" % (w, L, h), f,
                  [w * L / h, w, w / 2, f + h], "pounds",
                  "Mechanical advantage = length ÷ height = %d ÷ %d; force = %d × %d ÷ %d = %s pounds." % (L, h, w, h, L, num(f)))
    f = R.choice([20, 25, 40, 50, 60, 80, 100])
    d = R.choice([3, 4, 5, 6, 8, 10, 12, 15])
    return uq("A worker pushes a cart with a force of %d pounds for %d feet. How much work is done?" % (f, d), f * d, [f + d, f / d, f * d * 2, d / f * 100],
              "foot-pounds", "Work = force × distance = %d × %d = %d foot-pounds." % (f, d, f * d))


def mc_fluid(R, lv):
    k = R.randrange(3)
    if k == 0:
        a1 = R.choice([1, 2, 4, 5])
        a2 = a1 * R.choice([5, 10, 20, 25, 40, 50])
        f = R.choice([10, 20, 25, 40, 50, 100])
        return uq("In a hydraulic jack, a force of %d pounds is applied to a piston of %d square inch%s. What force does the large piston of %d square inches produce?"
                  % (f, a1, "" if a1 == 1 else "es", a2), f * a2 / a1, [f * a1 / a2, f + a2, f, f * a2], "pounds",
                  "Pressure is the same: %d ÷ %d = %s psi; %s × %d = %s pounds." % (f, a1, num(f / a1), num(f / a1), a2, num(f * a2 / a1)))
    if k == 1:
        f = R.choice([100, 200, 300, 400, 600, 800, 1200])
        a = R.choice([2, 4, 5, 10, 20, 25, 40])
        return uq("A force of %d pounds acts on an area of %d square inches. What is the pressure?" % (f, a), f / a, [f * a, a / f * 100, f - a, f / a / 2],
                  "pounds per square inch", "P = F ÷ A = %d ÷ %d = %s psi." % (f, a, num(f / a)))
    k2 = R.choice([5, 10, 20, 25, 40, 50])
    x = R.choice([1, 2, 3, 4, 5, 6])
    return uq("A spring stretches 1 inch for every %d pounds of force. How far does it stretch under %d pounds?" % (k2, k2 * x), x,
              [k2 * x * k2, x * 2, k2, x + 1], "inches" if x != 1 else "inch", "Stretch = force ÷ spring rate = %d ÷ %d = %d." % (k2 * x, k2, x))


MC_FACTS = [
    ("Which simple machine is a doorknob?", "a wheel and axle", ["a lever", "a wedge", "a pulley"]),
    ("Which simple machine is an axe blade?", "a wedge", ["a screw", "a pulley", "an inclined plane"]),
    ("Which simple machine is a ramp?", "an inclined plane", ["a lever", "a wedge", "a wheel and axle"]),
    ("Which simple machine is a seesaw?", "a lever", ["a pulley", "a wedge", "a screw"]),
    ("A screw is a form of which simple machine?", "an inclined plane wrapped around a cylinder", ["a lever", "a pulley", "a wheel and axle"]),
    ("In a first-class lever, where is the fulcrum?", "between the effort and the load", ["at one end, with the load in the middle", "at one end, with the effort in the middle", "under the load"]),
    ("A wheelbarrow is which class of lever?", "second class (load between fulcrum and effort)", ["first class (fulcrum in the middle)", "third class (effort in the middle)", "it is not a lever"]),
    ("A pair of tweezers is which class of lever?", "third class (effort between fulcrum and load)", ["first class (fulcrum in the middle)", "second class (load in the middle)", "it is not a lever"]),
    ("A single fixed pulley changes what?", "only the direction of the force", ["only the size of the force", "both size and direction", "neither size nor direction"]),
    ("Where should a load be placed in a truck to make it most stable?", "low and toward the center", ["high and toward the back", "high and toward the front", "on one side"]),
    ("Why is it easier to open a door by pushing near the knob than near the hinges?", "the longer lever arm gives more torque", ["the door is lighter there", "there is less friction there", "the hinges push back"]),
    ("What happens to the speed of the output gear when a small gear drives a large gear?", "it turns slower", ["it turns faster", "it turns at the same speed", "it stops"]),
    ("What happens to the torque when a small gear drives a large gear?", "it increases", ["it decreases", "it stays the same", "it becomes zero"]),
    ("Which reduces friction between moving parts?", "lubrication with oil or grease", ["adding sand", "tightening the bolts", "heating the parts"]),
    ("Why do tall cranes use large counterweights?", "to balance the torque of the load", ["to make the crane faster", "to reduce air resistance", "to cool the engine"]),
    ("What does a flywheel do in an engine?", "stores energy and smooths out rotation", ["cools the cylinders", "filters the fuel", "makes the spark"]),
    ("What kind of energy does a stretched spring have?", "potential energy", ["kinetic energy", "chemical energy", "nuclear energy"]),
    ("Water flows through a pipe that narrows. What happens to its speed in the narrow part?", "it speeds up", ["it slows down", "it stays the same", "it stops"]),
    ("Which shape is strongest for a bridge truss?", "the triangle", ["the square", "the circle", "the rectangle"]),
    ("Which wheel turns fastest in a belt drive?", "the smallest pulley", ["the largest pulley", "they all turn at the same speed", "the one farthest from the motor"]),
]


def mc_facts(R, lv):
    q, a, w = R.choice(MC_FACTS)
    w = list(w)
    R.shuffle(w)
    return item(q, a, w, "%s Answer: %s." % (q, a))


# ------------------------------------------------------------------ auto information
AUTO_PARTS = [
    ("piston", "moves up and down in the cylinder", "engine"),
    ("crankshaft", "turns the pistons’ up-and-down motion into rotation", "engine"),
    ("camshaft", "opens and closes the valves", "engine"),
    ("connecting rod", "links the piston to the crankshaft", "engine"),
    ("timing belt", "keeps the camshaft in step with the crankshaft", "engine"),
    ("piston rings", "seal the gap between the piston and the cylinder wall", "engine"),
    ("oil pump", "circulates oil through the engine", "lubrication"),
    ("oil filter", "removes dirt from the engine oil", "lubrication"),
    ("radiator", "releases engine heat into the air", "cooling"),
    ("thermostat", "controls coolant flow so the engine reaches the right temperature", "cooling"),
    ("water pump", "moves coolant through the engine and radiator", "cooling"),
    ("spark plug", "ignites the air-fuel mixture in a gasoline engine", "ignition"),
    ("ignition coil", "boosts battery voltage to fire the spark plugs", "ignition"),
    ("fuel injector", "sprays fuel into the engine", "fuel"),
    ("fuel pump", "moves fuel from the tank to the engine", "fuel"),
    ("air filter", "keeps dirt out of the air going into the engine", "fuel"),
    ("alternator", "charges the battery while the engine runs", "electrical"),
    ("starter motor", "turns the engine over to start it", "electrical"),
    ("battery", "supplies power to start the engine", "electrical"),
    ("catalytic converter", "changes harmful exhaust gases into less harmful ones", "exhaust"),
    ("muffler", "reduces exhaust noise", "exhaust"),
    ("oxygen sensor", "measures oxygen in the exhaust so the computer can adjust the fuel mixture", "exhaust"),
    ("clutch", "connects and disconnects the engine from a manual transmission", "drivetrain"),
    ("transmission", "changes gear ratios between the engine and the wheels", "drivetrain"),
    ("differential", "lets the drive wheels turn at different speeds in a turn", "drivetrain"),
    ("drive shaft", "carries power from the transmission to the rear axle", "drivetrain"),
    ("CV joint", "lets a front drive axle bend while it turns", "drivetrain"),
    ("master cylinder", "turns brake pedal force into hydraulic pressure", "brakes"),
    ("brake caliper", "squeezes the pads against the rotor", "brakes"),
    ("brake rotor", "the disc that the brake pads press against", "brakes"),
    ("brake shoes", "press outward against a drum to stop the wheel", "brakes"),
    ("shock absorber", "dampens the bouncing of the springs", "suspension"),
    ("coil spring", "supports the weight of the vehicle", "suspension"),
    ("tie rod", "connects the steering gear to the wheel", "steering"),
    ("ball joint", "lets the wheel pivot while it moves up and down", "suspension"),
    ("power steering pump", "supplies fluid pressure to make steering easier", "steering"),
    ("rack and pinion", "turns the steering wheel’s rotation into side-to-side motion of the wheels", "steering"),
    ("sway bar", "reduces body roll when the vehicle turns", "suspension"),
    ("strut", "combines a shock absorber and a spring support in one unit", "suspension"),
    ("wheel bearing", "lets the wheel spin smoothly on the axle", "suspension"),
    ("brake booster", "uses engine vacuum to make the brake pedal easier to push", "brakes"),
    ("brake pads", "press against the rotor to slow the wheel", "brakes"),
    ("parking brake", "holds the vehicle still when parked", "brakes"),
    ("flywheel", "smooths engine rotation and gives the starter a ring gear to turn", "engine"),
    ("cylinder head", "covers the top of the cylinders and holds the valves", "engine"),
    ("head gasket", "seals the cylinder head to the engine block", "engine"),
    ("intake manifold", "carries air to each cylinder", "fuel"),
    ("throttle body", "controls how much air enters the engine", "fuel"),
    ("fuel filter", "removes dirt from the fuel before it reaches the engine", "fuel"),
    ("exhaust manifold", "collects exhaust gases from the cylinders", "exhaust"),
    ("tailpipe", "carries exhaust gases out at the rear of the vehicle", "exhaust"),
    ("EGR valve", "sends some exhaust back into the engine to lower combustion temperature", "exhaust"),
    ("distributor", "sends high voltage to each spark plug in turn on older engines", "ignition"),
    ("spark plug wires", "carry high voltage from the coil to the spark plugs", "ignition"),
    ("radiator cap", "keeps the cooling system under pressure", "cooling"),
    ("coolant reservoir", "holds extra coolant as it expands and contracts", "cooling"),
    ("cooling fan", "pulls air through the radiator when the vehicle is moving slowly", "cooling"),
    ("voltage regulator", "keeps the charging voltage at the right level", "electrical"),
    ("headlight relay", "uses a small current to switch the larger headlight current", "electrical"),
    ("universal joint", "lets the drive shaft turn while it changes angle", "drivetrain"),
    ("torque converter", "connects the engine to an automatic transmission through fluid", "drivetrain"),
    ("transfer case", "sends power to both the front and rear axles in a four-wheel-drive vehicle", "drivetrain"),
    ("oil pan", "holds the engine oil at the bottom of the engine", "lubrication"),
    ("dipstick", "shows the level of oil in the engine", "lubrication"),
]
SYS = sorted({p[2] for p in AUTO_PARTS})
STROKES = ["intake", "compression", "power", "exhaust"]
SYMPT = [
    ("The engine overheats and the temperature gauge reads high.", "a failed thermostat or low coolant", ["a worn muffler", "low tire pressure", "a dirty air filter in the cabin"]),
    ("The engine cranks but will not start, and there is no spark at the plugs.", "a bad ignition coil", ["a worn shock absorber", "a loose tie rod", "a clogged oil filter"]),
    ("Clicking is heard and the engine will not crank when the key is turned.", "a dead battery or bad starter", ["a worn timing belt", "a leaking radiator", "a bad muffler"]),
    ("The battery warning light comes on while driving.", "a failing alternator", ["a bad fuel injector", "worn brake pads", "a low tire"]),
    ("The brake pedal feels soft and sinks toward the floor.", "air or a leak in the brake lines", ["a bad spark plug", "a worn clutch", "a clogged air filter"]),
    ("A squealing noise comes from the wheels when braking.", "worn brake pads", ["a bad thermostat", "low engine oil", "a loose gas cap"]),
    ("Blue smoke comes from the exhaust.", "the engine is burning oil", ["the engine is burning coolant", "the fuel mixture is too lean", "the muffler has a hole"]),
    ("White, sweet-smelling smoke comes from the exhaust.", "coolant is leaking into the cylinders", ["the engine is burning oil", "the air filter is dirty", "the tires are underinflated"]),
    ("Black smoke comes from the exhaust.", "the engine is running rich (too much fuel)", ["coolant is in the cylinders", "the engine is burning oil", "the battery is weak"]),
    ("The car bounces several times after going over a bump.", "worn shock absorbers", ["a bad alternator", "a weak battery", "a clogged fuel filter"]),
    ("The car pulls to one side while driving straight.", "poor wheel alignment or uneven tire pressure", ["a bad thermostat", "a weak battery", "a dirty air filter"]),
    ("The engine misfires and runs roughly.", "a worn spark plug", ["a worn shock absorber", "a bad brake rotor", "a loose muffler"]),
    ("A clicking sound comes from the front wheels when turning sharply.", "a worn CV joint", ["a bad oil pump", "a weak battery", "a stuck thermostat"]),
    ("The headlights dim when the engine idles and brighten when it is revved.", "a weak alternator or loose drive belt", ["a bad brake booster", "a worn tie rod", "a clogged muffler"]),
    ("A high-pitched squeal comes from under the hood when the engine starts.", "a loose or worn drive belt", ["low brake fluid", "a bad oxygen sensor", "a flat tire"]),
    ("The engine runs hot only when the car sits in traffic.", "a cooling fan that is not working", ["worn spark plugs", "a bad starter", "a low tire"]),
    ("The steering wheel shakes at highway speeds.", "wheels that are out of balance", ["a weak battery", "a bad thermostat", "a dirty fuel filter"]),
    ("The engine loses power going uphill and sputters.", "a clogged fuel filter", ["a worn brake rotor", "a bad headlight relay", "a loose gas cap"]),
    ("The oil pressure warning light comes on.", "low oil level or a failing oil pump", ["a bad tie rod", "worn brake shoes", "a dirty cabin filter"]),
    ("A rotten-egg smell comes from the exhaust.", "a failing catalytic converter", ["a leaking power steering pump", "a bad starter", "low tire pressure"]),
    ("The engine speed rises but the car does not speed up in a manual transmission car.", "a slipping clutch", ["a bad oxygen sensor", "a weak battery", "a leaking radiator cap"]),
    ("Grinding is heard when shifting gears in a manual transmission.", "a clutch that does not fully disengage", ["a bad fuel pump", "a worn muffler", "a loose sway bar"]),
    ("The brakes pulse when stopping.", "warped brake rotors", ["a bad alternator", "a clogged air filter", "a worn timing belt"]),
    ("Coolant is found in the engine oil, which looks milky.", "a blown head gasket", ["a worn brake pad", "a bad starter", "a loose tailpipe"]),
]
AUTO_MISC = [
    ("What does the number 5W-30 on a can of motor oil describe?", "the oil’s viscosity", ["the oil’s price grade", "the number of quarts", "the oil change interval in thousands of miles"]),
    ("What does a car’s cooling system mix with water?", "antifreeze (ethylene glycol)", ["motor oil", "brake fluid", "gasoline"]),
    ("What does a diesel engine use instead of spark plugs to ignite fuel?", "heat from compressing the air", ["a magneto", "an ignition coil", "a carburetor"]),
    ("What does the tachometer show?", "engine speed in revolutions per minute", ["vehicle speed", "oil pressure", "fuel level"]),
    ("What does the odometer show?", "the total distance the vehicle has traveled", ["engine speed", "coolant temperature", "battery voltage"]),
    ("What is the purpose of the PCV valve?", "to send crankcase gases back into the engine to be burned", ["to control coolant flow", "to regulate tire pressure", "to start the engine"]),
    ("What does ABS stand for on a vehicle?", "anti-lock braking system", ["automatic brake sensor", "air bag system", "axle balance system"]),
    ("What voltage does a standard car battery supply?", "about 12 volts", ["about 6 volts", "about 24 volts", "about 120 volts"]),
]


def auto(R, lv):
    k = R.randrange(7)
    if k <= 1:
        nm, d, s = R.choice(AUTO_PARTS)
        others = [p for p in AUTO_PARTS if p[0] != nm]
        R.shuffle(others)
        return item("What does the %s do in a vehicle?" % nm, d[0].upper() + d[1:], [o[1][0].upper() + o[1][1:] for o in others],
                    "The %s %s." % (nm, d))
    if k == 2:
        nm, d, s = R.choice(AUTO_PARTS)
        others = [p for p in AUTO_PARTS if p[0] != nm]
        R.shuffle(others)
        return item("Which part %s?" % d, "the " + nm, ["the " + o[0] for o in others], "The %s %s." % (nm, d))
    if k == 3:
        s = R.choice(SYS)
        ins = [p for p in AUTO_PARTS if p[2] == s]
        out = [p for p in AUTO_PARTS if p[2] != s]
        a = R.choice(ins)
        R.shuffle(out)
        return item("Which part belongs to the %s system?" % s, "the " + a[0], ["the " + o[0] for o in out],
                    "The %s is part of the %s system: it %s." % (a[0], s, a[1]))
    if k == 4 and R.random() < 0.5:
        nm, d, s = R.choice(AUTO_PARTS)
        return item("The %s is part of which system?" % nm, "the %s system" % s, ["the %s system" % x for x in R.sample([y for y in SYS if y != s], 3)],
                    "The %s %s, so it belongs to the %s system." % (nm, d, s))
    if k == 4:
        i = R.randrange(4)
        if R.random() < 0.5:
            return item("In a four-stroke engine, which stroke comes after the %s stroke?" % STROKES[i], STROKES[(i + 1) % 4],
                        [x for x in STROKES if x != STROKES[(i + 1) % 4]], "The order is intake, compression, power, exhaust.")
        return item("In a four-stroke engine, on which stroke is the air-fuel mixture squeezed before ignition?", "compression",
                    ["intake", "power", "exhaust"], "The order is intake, compression, power, exhaust; the mixture is squeezed on the compression stroke.") \
            if R.random() < 0.4 else item("In a four-stroke engine, on which stroke does burning fuel push the piston down?", "power",
                                          ["intake", "compression", "exhaust"], "The burning mixture drives the piston down on the power stroke.")
    if k == 5:
        s, a, w = R.choice(SYMPT)
        w = list(w)
        R.shuffle(w)
        return item("What is the most likely cause? " + s, a, w, "%s Most likely cause: %s." % (s, a))
    q, a, w = R.choice(AUTO_MISC)
    w = list(w)
    R.shuffle(w)
    return item(q, a, w, "%s Answer: %s." % (q, a))


def auto_calc(R, lv):
    k = R.randrange(5)
    if k == 3:
        cyl = R.choice([4, 6, 8])
        bore = R.choice([3.0, 3.5, 4.0, 4.5])
        stroke = R.choice([3.0, 3.25, 3.5, 3.75, 4.0])
        one = 0.7854 * bore * bore * stroke
        tot = one * cyl
        return uq("A %d-cylinder engine has a bore of %s inches and a stroke of %s inches. About what is its displacement? (Displacement = 0.7854 × bore² × stroke × cylinders.)"
                  % (cyl, num(bore), num(stroke)), round(tot), [round(x) for x in (one, bore * stroke * cyl, tot * 2, 0.7854 * bore * stroke * cyl)], "cubic inches",
                  "0.7854 × %s² × %s × %d ≈ %d cubic inches." % (num(bore), num(stroke), cyl, round(tot)))
    if k == 4:
        rat = R.choice([2, 2.5, 3, 3.5, 4])
        rpm = R.choice([1500, 2000, 2400, 2800, 3000, 3600])
        out = rpm / rat
        if out != int(out):
            return None
        where = R.choice(["the transmission output shaft", "the drive shaft", "the axle"])
        return uq("The engine turns at %s rpm through a %s:1 gear reduction. How fast does %s turn?" % (num(rpm, 6), num(rat), where), out,
                  [rpm * rat, rpm - rat * 100, out * 2, rpm / (rat + 1)], "rpm",
                  "A %s:1 reduction divides the speed by %s: %s ÷ %s = %s rpm." % (num(rat), num(rat), num(rpm, 6), num(rat), num(out, 6)))
    if k == 0:
        w = R.choice([185, 195, 205, 215, 225, 235, 245, 265])
        ar = R.choice([45, 50, 55, 60, 65, 70, 75])
        rim = R.choice([14, 15, 16, 17, 18, 19, 20])
        part = R.choice(["w", "a", "r"])
        code = "P%d/%dR%d" % (w, ar, rim)
        opts = {"w": "the tire is %d millimeters wide" % w, "a": "the sidewall height is %d%% of the tire’s width" % ar,
                "r": "the tire fits a %d-inch wheel" % rim}
        wrongs = {"w": ["the tire is %d inches wide" % w, "the tire can carry %d pounds" % w, "the tire has %d tread blocks" % w],
                  "a": ["the tire is %d millimeters tall" % ar, "the tire is rated for %d mph" % ar, "the tire has %d%% tread left" % ar],
                  "r": ["the tire is %d inches wide" % rim, "the tire has a load index of %d" % rim, "the tire has %d plies" % rim]}
        num_ = {"w": w, "a": ar, "r": rim}[part]
        return item("A tire is marked %s. What does the %d tell you?" % (code, num_), opts[part], wrongs[part],
                    "In %s, %d is the width in millimeters, %d is the aspect ratio (sidewall height as a percent of width) and R%d means a radial tire for a %d-inch wheel."
                    % (code, w, ar, rim, rim))
    if k == 1:
        mi = R.randrange(150, 600, 10)
        g = R.choice([5, 6, 8, 10, 12, 15, 20])
        m = mi / g
        if m != round(m, 1):
            return None
        veh = R.choice(["pickup", "sedan", "SUV", "delivery van", "jeep", "hybrid"])
        return uq("A %s goes %d miles on %d gallons of gas. What is its fuel economy?" % (veh, mi, g), m, [mi * g, g / mi * 100, m * 2, m - 5],
                  "miles per gallon", "%d ÷ %d = %s miles per gallon." % (mi, g, num(m)))
    a = R.choice([8, 9, 10, 11, 12])
    tot = R.choice([400, 450, 500, 550, 600])
    clr = tot / a
    sw = tot - clr
    return item("A cylinder holds %d cc with the piston at the bottom and %s cc with the piston at the top. What is the compression ratio?" % (tot, num(clr)),
                "%d:1" % a, ["%s:1" % num(x) for x in (sw / clr - 1 if sw / clr - 1 != a else a + 2, a + 1, a - 1, a * 2)],
                "Compression ratio = largest volume ÷ smallest volume = %d ÷ %s = %d." % (tot, num(clr), a))


# ------------------------------------------------------------------ shop information
TOOLS = [
    ("crosscut saw", "cutting wood across the grain"), ("ripsaw", "cutting wood along the grain"), ("coping saw", "cutting curves in thin wood"),
    ("hacksaw", "cutting metal"), ("miter box", "guiding a saw to cut accurate angles"), ("wood chisel", "removing small pieces of wood to shape a joint"),
    ("hand plane", "shaving wood to make a surface smooth and flat"), ("rasp", "rough shaping of wood"), ("file", "smoothing and shaping metal"),
    ("awl", "punching small starter holes"), ("center punch", "marking a spot so a drill bit will not wander"), ("cold chisel", "cutting or chipping metal"),
    ("ball-peen hammer", "shaping metal and striking punches"), ("claw hammer", "driving and pulling nails"), ("mallet", "striking a chisel without damaging it"),
    ("torque wrench", "tightening a bolt to an exact tightness"), ("Allen wrench", "turning screws with a hexagonal socket"), ("pipe wrench", "gripping and turning round pipes"),
    ("adjustable wrench", "turning nuts and bolts of different sizes"), ("needle-nose pliers", "gripping small objects in tight spaces"),
    ("locking pliers", "clamping onto an object and holding it"), ("wire stripper", "removing insulation from electrical wire"),
    ("try square", "checking that a corner is 90 degrees"), ("carpenter’s level", "checking that a surface is horizontal"),
    ("plumb bob", "checking that something is exactly vertical"), ("chalk line", "marking a long straight line"),
    ("micrometer", "measuring very small thicknesses precisely"), ("feeler gauge", "measuring narrow gaps, such as spark plug gaps"),
    ("vernier caliper", "measuring inside and outside diameters"), ("C-clamp", "holding pieces together while glue dries"),
    ("bench vise", "holding work firmly on a workbench"), ("countersink bit", "making a cone-shaped hole so a screw head sits flush"),
    ("hole saw", "cutting large round holes"), ("soldering iron", "melting solder to join wires"), ("tin snips", "cutting sheet metal"),
    ("router", "cutting grooves and shaping edges in wood"), ("jigsaw", "cutting curves with a power saw"), ("circular saw", "making long straight cuts in boards and plywood"),
    ("tap", "cutting threads inside a hole"), ("die", "cutting threads on the outside of a rod"), ("nail set", "driving a nail head below the surface"),
    ("socket wrench", "turning nuts and bolts quickly with a ratchet"), ("box-end wrench", "gripping all six sides of a nut so it will not round off"),
    ("pry bar", "lifting or separating pieces of material"), ("putty knife", "spreading or scraping filler and paint"), ("utility knife", "cutting drywall, carpet and cardboard"),
    ("spokeshave", "shaping curved wooden edges"), ("dovetail saw", "making fine, accurate cuts for joints"), ("tape measure", "measuring long distances"),
    ("framing square", "marking right angles on large boards"), ("sliding T-bevel", "copying and marking any angle"), ("stud finder", "locating framing behind a wall"),
    ("pipe cutter", "cutting copper or steel pipe with a clean square end"), ("flaring tool", "shaping the end of a metal tube for a fitting"),
    ("rivet gun", "setting rivets"), ("grinder", "sharpening tools and smoothing metal"), ("orbital sander", "smoothing a wood surface before finishing"),
    ("trowel", "spreading and smoothing mortar or concrete"), ("float", "smoothing the surface of fresh concrete"), ("crimping tool", "attaching connectors to the ends of wires"),
    ("Phillips screwdriver", "turning screws with a cross-shaped slot"), ("flat-blade screwdriver", "turning screws with a single straight slot"),
    ("Torx driver", "turning screws with a six-pointed star socket"), ("drill press", "drilling holes straight and at an exact depth"),
    ("table saw", "ripping boards to an exact width"), ("brad nailer", "driving small nails for trim"), ("multimeter", "testing voltage, current and resistance"),
]
FAST = [
    ("lag screw", "a heavy wood screw with a square or hex head, turned with a wrench"),
    ("carriage bolt", "a bolt with a round, smooth head and a square neck that keeps it from turning"),
    ("rivet", "a permanent metal fastener whose end is flattened after it is put in"),
    ("cotter pin", "a split pin bent over to keep a nut or pin from coming loose"),
    ("lock washer", "a split washer that keeps a nut from loosening"),
    ("wing nut", "a nut with two flat “wings” that can be tightened by hand"),
    ("finishing nail", "a nail with a small head that can be hidden below the surface"),
    ("common nail", "a nail with a thick shank and a wide, flat head for framing"),
    ("toggle bolt", "a bolt with spring wings for hanging things on hollow walls"),
    ("machine screw", "a blunt-ended screw used with a nut or a threaded hole"),
]
PENNY = {2: "1", 3: "1¼", 4: "1½", 5: "1¾", 6: "2", 7: "2¼", 8: "2½", 9: "2¾", 10: "3", 12: "3¼", 16: "3½", 20: "4"}


MAT = ["board", "pipe", "length of trim", "piece of molding", "rod", "plank", "length of conduit", "metal bar"]


def mixed(x):
    x = F(x)
    w, r = divmod(x.numerator, x.denominator)
    if r == 0:
        return "%d inches" % w
    return ("%d %d/%d inches" % (w, r, x.denominator)) if w else "%d/%d inch" % (r, x.denominator)


def shop_calc(R, lv):
    k = R.randrange(4)
    if k == 0:
        den = R.choice([2, 4, 8, 16])
        a = F(R.randrange(24 * den, 96 * den), den)
        b = F(R.randrange(4 * den, 20 * den), den)
        m = R.choice(MAT)
        left = a - b
        return item("A %s is %s long. A piece %s long is cut off. How much is left (ignore the saw cut)?" % (m, mixed(a), mixed(b)), mixed(left),
                    [mixed(x) for x in (a + b, left + 1, left - F(1, den) if left > 1 else left + F(1, 2), int(a) - int(b)) if F(x) != left],
                    "%s − %s = %s." % (mixed(a), mixed(b), mixed(left)))
    if k == 1:
        L, W = R.choice([10, 12, 15, 18, 20, 24, 27, 30, 36]), R.choice([6, 8, 9, 10, 12, 15, 18])
        d = R.choice([F(1, 3), F(1, 2), F(1, 4), F(2, 3)])
        din = int(d * 12)
        yd = F(L * W, 1) * d / 27
        def y(x):
            x = F(x)
            return (num(float(x)) if x.denominator != 1 else "%d" % x) + " cubic yards"
        return item("A %d-foot by %d-foot slab is poured %d inches thick. How much concrete is needed?" % (L, W, din), y(yd),
                    [y(x) for x in (L * W * din / 27, F(L * W, 1) * d, yd * 3, F(L * W * din, 12)) if F(x) != yd],
                    "Volume = %d × %d × %s ft = %s cubic feet; ÷ 27 = %s." % (L, W, num(float(d)), num(float(L * W * d)), y(yd)))
    if k == 2:
        a = R.choice([700, 1050, 1400, 1750, 2100, 2800])
        c = 350
        g = a / c
        surf = R.choice(["walls", "a fence", "a deck", "the siding", "a ceiling"])
        return uq("One gallon of paint covers 350 square feet. How many gallons are needed for %d square feet of %s (one coat)?" % (a, surf), g,
                  [a / 100, g * 2, g + 1, a / 35], "gallons", "%d ÷ 350 = %s gallons." % (a, num(g)))
    n = R.randrange(3, 9)
    each = F(R.randrange(8, 40), 1) + F(R.choice([0, 1, 1, 3]), 4)
    kerf = F(1, 8)
    tot = each * n + kerf * (n - 1)
    return item("You need %d pieces each %s long, and each saw cut wastes 1/8 inch. What is the shortest board that will do (cuts only between pieces)?"
                % (n, mixed(each)), mixed(tot), [mixed(x) for x in (each * n, tot + kerf, each * n + kerf * n + 1, each * (n + 1)) if F(x) != tot],
                "%d × %s + %d cuts × 1/8 inch = %s." % (n, mixed(each), n - 1, mixed(tot)))


def shop(R, lv):
    k = R.randrange(6)
    if k <= 1:
        nm, use = R.choice(TOOLS)
        others = [t for t in TOOLS if t[0] != nm]
        R.shuffle(others)
        if k == 0:
            return item("Which tool is best for %s?" % use, "a " + nm if nm[0] not in "aeiouA" else "an " + nm,
                        [("an " if o[0][0] in "aeiouA" else "a ") + o[0] for o in others], "A %s is used for %s." % (nm, use))
        return item("What is a %s used for?" % nm, use[0].upper() + use[1:], [o[1][0].upper() + o[1][1:] for o in others],
                    "A %s is used for %s." % (nm, use))
    if k == 2:
        nm, d = R.choice(FAST)
        others = [f for f in FAST if f[0] != nm]
        R.shuffle(others)
        return item("Which fastener is %s?" % d, "a " + nm, ["a " + o[0] for o in others], "A %s is %s." % (nm, d))
    if k == 3:
        d = R.choice(sorted(PENNY))
        ws = [PENNY[x] for x in sorted(PENNY) if x != d]
        R.shuffle(ws)
        return item("How long is a %dd (%d-penny) nail?" % (d, d), PENNY[d] + " inches" if d != 2 else "1 inch", [w + (" inches" if w != "1" else " inch") for w in ws],
                    "Nail lengths: 2d = 1 inch, adding ¼ inch per penny up to 10d = 3 inches; 12d = 3¼, 16d = 3½ and 20d = 4 inches.")
    if k == 4:
        t = R.choice([1, 2])
        w = R.choice([4, 6, 8, 10, 12])
        L = R.choice([6, 8, 10, 12, 14, 16])
        n = R.choice([1, 2, 3, 4, 5, 6, 10])
        bf = F(t * w * L, 12) * n
        def bfs(x):
            x = F(x)
            return ("%d" % x if x.denominator == 1 else num(float(x))) + " board feet"
        return item("How many board feet are in %s of %d-inch by %d-inch lumber, %d feet long? (Use nominal sizes.)" % ("one board" if n == 1 else "%d boards" % n, t, w, L),
                    bfs(bf), [bfs(x) for x in (t * w * L * n, F(t * w * L, 144) * n, F(t * w, 12) * n, bf * 2) if F(x) != bf],
                    "Board feet = thickness (in) × width (in) × length (ft) ÷ 12 = %d × %d × %d ÷ 12 = %s per board." % (t, w, L, bfs(F(t * w * L, 12))))
    pairs = [(F(1, 2), F(3, 8)), (F(3, 4), F(5, 8)), (F(1, 4), F(5, 16)), (F(7, 16), F(1, 2)), (F(5, 8), F(9, 16)), (F(3, 8), F(5, 16)), (F(11, 16), F(3, 4))]
    a, b = R.choice(pairs)
    big = max(a, b)
    def fr(x):
        return "%d/%d inch" % (x.numerator, x.denominator)
    return item("Which drill bit is larger: %s or %s?" % (fr(a), fr(b)), fr(big), [fr(min(a, b)), "they are the same size", "it depends on the length of the bit"],
                "Compare with a common denominator: %s = %d/16 and %s = %d/16." % (fr(a), a * 16, fr(b), b * 16))


MAKERS = {"ar_percent": ar_percent, "ar_motion": ar_motion, "ar_number": ar_number, "ar_measure": ar_measure,
          "ei_ohm": ei_ohm, "ei_color": ei_color, "ei_facts": ei_facts, "mc_lever": mc_lever, "mc_fluid": mc_fluid, "mc_facts": mc_facts,
          "auto": auto, "auto_calc": auto_calc, "shop": shop, "shop_calc": shop_calc}


# ------------------------------------------------------------------ lessons for units without a source unit
from us_ap_own import body

TEXT = {
    "circuits": (body(["<b>Ohm’s law</b>: voltage = current × resistance (V = I × R). Cover the quantity you want: I = V ÷ R, R = V ÷ I.",
                       "<b>Power</b> is P = V × I, measured in watts. Energy used = power × time; 1,000 watts for 1 hour is 1 kilowatt-hour.",
                       "In <b>series</b>, resistances add and the same current flows through every part. In <b>parallel</b>, every branch has the same voltage and the total resistance is smaller than the smallest branch; for two resistors R = (R₁ × R₂) ÷ (R₁ + R₂).",
                       "Resistor <b>color codes</b>: black 0, brown 1, red 2, orange 3, yellow 4, green 5, blue 6, violet 7, gray 8, white 9. The first two bands are digits, the third is the number of zeros."],
                      [("A 12-volt battery drives a 4-ohm lamp. What current flows?", ["I = V ÷ R", "= 12 ÷ 4"], "3 amperes"),
                       ("Two 6-ohm resistors are in parallel. What is the total resistance?", ["(6 × 6) ÷ (6 + 6)", "= 36 ÷ 12"], "3 ohms")],
                      ["Adding resistances that are in parallel (that rule is for series).", "Mixing up watts (power) and watt-hours (energy).",
                       "Reading the third color band as a digit instead of the multiplier."]),
                 [{"q": "What is Ohm’s law?", "a": "Voltage equals current times resistance: V = I × R. If you know two of the three, you can find the third."},
                  {"q": "How do series and parallel circuits differ?", "a": "In series, parts share one path, resistances add and one break stops all current. In parallel, each part has its own path and the same voltage, so one break leaves the others working."},
                  {"q": "How do I read a resistor’s color bands?", "a": "The first two bands give two digits and the third gives the number of zeros: red, violet, orange is 27 followed by three zeros, or 27,000 ohms (27 kΩ)."}]),
    "components": (body(["Each component has one main job: a <b>resistor</b> limits current, a <b>capacitor</b> stores charge, a <b>diode</b> lets current flow one way, a <b>transistor</b> switches or amplifies, a <b>transformer</b> changes AC voltage.",
                         "Meters: an <b>ammeter</b> measures current and is connected in series; a <b>voltmeter</b> measures voltage and is connected in parallel; an <b>ohmmeter</b> measures resistance with the power off.",
                         "U.S. outlets supply about 120 volts AC at 60 hertz. In house wiring the hot wire is usually black, the neutral is white and the ground is green or bare.",
                         "Safety devices: a <b>fuse</b> melts and must be replaced; a <b>circuit breaker</b> trips and can be reset; a <b>GFCI</b> outlet cuts power when current leaks to ground."],
                        [("Which device changes AC to DC?", ["A diode passes current one way", "A rectifier uses diodes to do this"], "a rectifier"),
                         ("How is an ammeter connected?", ["All the current must pass through it"], "in series")],
                        ["Connecting an ammeter in parallel, which can short the circuit.", "Confusing a capacitor (stores charge) with a battery (stores chemical energy).",
                         "Thinking the white wire is the ground; it is the neutral."]),
                   [{"q": "What is the difference between AC and DC?", "a": "Direct current flows one way, as from a battery. Alternating current reverses direction many times a second, as from a wall outlet (60 times a second in the U.S.)."},
                    {"q": "What is a short circuit?", "a": "A path with almost no resistance, so a very large current flows. Fuses and breakers protect against it."},
                    {"q": "Which materials conduct electricity?", "a": "Metals such as copper, silver and aluminum are good conductors. Rubber, glass, plastic and dry wood are insulators."}]),
    "auto": (body(["Learn each part with its <b>system</b>: engine (pistons, crankshaft, camshaft), cooling (radiator, thermostat, water pump), ignition (spark plugs, coil), fuel (pump, injectors, filter), electrical (battery, alternator, starter), drivetrain (clutch, transmission, differential) and brakes (master cylinder, calipers, pads, rotors).",
                   "A gasoline engine works on the <b>four-stroke cycle</b>: intake, compression, power, exhaust. A diesel engine has no spark plugs; compressed hot air ignites the fuel.",
                   "Troubleshooting starts from the symptom: overheating points to cooling, no crank points to the battery or starter, a soft brake pedal points to air or a leak in the brake lines.",
                   "Tire size P215/65R15: 215 mm wide, sidewall 65% of the width, radial, for a 15-inch wheel. Fuel economy = miles ÷ gallons."],
                  [("Which stroke follows compression?", ["Order: intake, compression, power, exhaust"], "power"),
                   ("A truck goes 300 miles on 15 gallons. What is its fuel economy?", ["300 ÷ 15"], "20 miles per gallon")],
                  ["Mixing up the alternator (charges the battery while running) and the starter (cranks the engine).",
                   "Thinking the camshaft turns the wheels; it opens and closes the valves.", "Reading the 65 in a tire size as a height in millimeters; it is a percent of the width."]),
             [{"q": "What does the alternator do?", "a": "It is driven by the engine and makes electricity to run the electrical system and recharge the battery."},
              {"q": "What is the four-stroke cycle?", "a": "Intake (draw in air and fuel), compression (squeeze it), power (it burns and pushes the piston down) and exhaust (push out the burned gases)."},
              {"q": "What does blue exhaust smoke mean?", "a": "Usually that the engine is burning oil, for example past worn piston rings or valve seals."}]),
    "shop": (body(["Pick the tool by the job: a <b>crosscut saw</b> cuts across the grain, a <b>ripsaw</b> along it, a <b>coping saw</b> cuts curves and a <b>hacksaw</b> cuts metal.",
                   "Layout and measuring: a <b>try square</b> checks 90° corners, a <b>level</b> checks horizontal, a <b>plumb bob</b> checks vertical, a <b>micrometer</b> or <b>caliper</b> measures small sizes precisely.",
                   "Nail sizes use the penny (d) system: 2d is 1 inch and each penny adds ¼ inch up to 10d = 3 inches; 16d is 3½ inches.",
                   "Lumber is sold by the <b>board foot</b>: thickness (in) × width (in) × length (ft) ÷ 12."],
                  [("How many board feet are in a 2 × 6 board 8 feet long?", ["2 × 6 × 8 ÷ 12", "= 96 ÷ 12"], "8 board feet"),
                   ("How long is an 8d nail?", ["2d = 1 inch, +¼ inch per penny", "8d = 1 + 6 × ¼"], "2½ inches")],
                  ["Using a ripsaw for a crosscut (it tears the fibers).", "Forgetting to divide by 12 when finding board feet.",
                   "Confusing a tap (inside threads) with a die (outside threads)."]),
             [{"q": "What is the difference between a tap and a die?", "a": "A tap cuts threads inside a hole so a bolt can screw in; a die cuts threads on the outside of a rod to make a bolt."},
              {"q": "What is a torque wrench for?", "a": "Tightening a nut or bolt to an exact tightness given by the manufacturer, such as wheel lug nuts or cylinder head bolts."},
              {"q": "What does “16d” mean on a box of nails?", "a": "It is the penny size: a 16d (16-penny) nail is 3½ inches long."}]),
    "machines": (body(["Machines trade <b>force for distance</b>: you push with less force over a longer distance. Work = force × distance stays the same (ignoring friction).",
                       "<b>Levers</b> balance when weight × its distance from the fulcrum = effort × its distance. A <b>block and tackle</b> divides the load by the number of supporting ropes.",
                       "<b>Gears</b>: meshing gears turn in opposite directions. Speed × number of teeth is the same for both, so a small gear driving a big gear turns it slower with more torque.",
                       "An <b>inclined plane</b> has mechanical advantage length ÷ height."],
                      [("A 120-lb load sits 2 ft from the fulcrum. What effort 6 ft away balances it?", ["120 × 2 = F × 6", "F = 240 ÷ 6"], "40 pounds"),
                       ("A 20-tooth gear at 300 rpm drives a 60-tooth gear. How fast does the big gear turn?", ["300 × 20 = n × 60"], "100 rpm")],
                      ["Multiplying instead of dividing by the mechanical advantage.", "Forgetting that each meshing gear reverses direction.",
                       "Counting the rope pulled by the worker as a supporting rope when it pulls down."]),
                 [{"q": "What is mechanical advantage?", "a": "How many times a machine multiplies the input force: output force ÷ input force. A ramp 12 ft long and 3 ft high has a mechanical advantage of 4."},
                  {"q": "Which way does the third gear in a row turn?", "a": "The same way as the first: each meshing gear reverses direction, so gears 1, 3 and 5 turn one way and 2, 4 and 6 the other."},
                  {"q": "Does a machine save work?", "a": "No. It can reduce the force needed, but the distance grows, so the work is the same or a little more because of friction."}]),
    "fluids": (body(["<b>Pressure = force ÷ area</b>. A hydraulic system passes the same pressure everywhere, so a small force on a small piston makes a large force on a large piston.",
                     "A <b>spring</b> stretches in proportion to the force (Hooke’s law): double the force, double the stretch.",
                     "Fluids speed up where a pipe narrows. Objects are most stable with a low center of gravity and a wide base.",
                     "Newton’s laws: a net force changes motion; force = mass × acceleration; every action has an equal and opposite reaction."],
                    [("A 50-lb force acts on a 2 in² piston connected to a 40 in² piston. What force results?", ["Pressure = 50 ÷ 2 = 25 psi", "25 × 40"], "1,000 pounds"),
                     ("A spring stretches 1 inch per 10 pounds. How far under 40 pounds?", ["40 ÷ 10"], "4 inches")],
                    ["Multiplying force by area instead of dividing to get pressure.", "Thinking water slows down in a narrow pipe.",
                     "Thinking a heavier object always falls faster (without air resistance, they fall together)."]),
               [{"q": "How does a hydraulic jack lift a car?", "a": "Pressure applied to a small piston is passed through the fluid to a large piston. The force grows in proportion to the area, so a small push lifts a heavy load."},
                {"q": "Why do race cars sit low to the ground?", "a": "A low center of gravity makes them more stable and less likely to tip in turns."},
                {"q": "What is Hooke’s law?", "a": "The stretch of a spring is proportional to the force on it, up to its elastic limit."}]),
}
