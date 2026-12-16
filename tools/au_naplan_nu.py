# -*- coding: utf-8 -*-
"""NAPLAN Numeracy: units that the KS2 SATs makers do not cover (Australian content written here):
chance, money and financial maths, time and timetables, and the Year 7-9 algebra (equations, indices, expressions)."""
import re
from fractions import Fraction as F
from math import gcd
from sci_common import lesson
from uk_11p_ma import TIER
from au_hs import comma

M = "−"
NAMES = ["Ava", "Jack", "Mia", "Oliver", "Isla", "Lachlan", "Chloe", "Noah", "Zoe", "Liam", "Ruby", "Cooper", "Grace", "Hamish", "Matilda",
         "Ethan", "Sienna", "Harrison", "Lily", "Riley", "Charlotte", "Archie", "Ella", "Jayden", "Amelia", "Lucas", "Indi", "Tahlia", "Kai", "Priya"]
GIRLS = {"Ava", "Mia", "Isla", "Chloe", "Zoe", "Ruby", "Grace", "Matilda", "Sienna", "Lily", "Charlotte", "Ella", "Amelia", "Indi", "Tahlia", "Priya"}


def she(n):
    return "she" if n in GIRLS else "he"


def her(n):
    return "her" if n in GIRLS else "his"


def it4(q, ans, wrong, e):
    w = []
    for x in wrong:
        x = str(x)
        if x.strip().lower() != str(ans).strip().lower() and x.strip().lower() not in [y.strip().lower() for y in w]:
            w.append(x)
    if len(w) < 3:
        return None
    return {"q": q, "c": [str(ans)] + w[:3], "a": 0, "e": e}


def fr(x):
    x = F(x)
    if x.denominator == 1:
        return str(x.numerator)
    return "<span class='fr'><span class='fn'>%d</span><span class='fd'>%d</span></span>" % (x.numerator, x.denominator)


def frp(n, d):
    return "<span class='fr'><span class='fn'>%d</span><span class='fd'>%d</span></span>" % (n, d)


def sn(n):
    n = F(n)
    s = fr(abs(n)) if n.denominator != 1 else comma(abs(n.numerator))
    return (M + s) if n < 0 else s


def money(c):
    """cents -> $3.45, $12, 75c, $12 500"""
    c = int(round(c))
    if 0 < c < 100:
        return "%dc" % c
    d, r = divmod(c, 100)
    return "$" + comma(d) + ("" if r == 0 else ".%02d" % r)


def dec(x, p=2):
    s = ("%." + str(p) + "f") % x
    s = s.rstrip("0").rstrip(".") if "." in s else s
    return s


def pick(R, xs):
    return xs[R.randrange(len(xs))]


# ============================================================ chance
WORDS5 = ["impossible", "unlikely", "an even chance", "likely", "certain"]
COL = ["red", "blue", "green", "yellow", "purple", "orange", "white", "black", "pink"]
THINGS = [("marbles", "marble", "a bag"), ("counters", "counter", "a box"), ("lollies", "lolly", "a jar"), ("socks", "sock", "a drawer"),
          ("cards", "card", "a pile"), ("pencils", "pencil", "a tin"), ("balls", "ball", "a bucket"), ("buttons", "button", "a jar")]


def likely_word(p):
    return WORDS5[0] if p == 0 else WORDS5[4] if p == 1 else WORDS5[2] if p == F(1, 2) else WORDS5[1] if p < F(1, 2) else WORDS5[3]


def ch_words(R, lv):
    pl, sg, box = pick(R, THINGS)
    cs = R.sample(COL, 3)
    k = R.randrange(4)
    a = R.randint(0, 9 + int(lv * 12))
    b = R.randint(1, 9 + int(lv * 12))
    if k == 0:
        a = 0
    if k == 1:
        b = 0
        a = max(a, 1)
    tot = a + b
    if tot == 0:
        return None
    p = F(a, tot)
    q = "%s has %d %s %s and %d %s %s. One %s is taken out without looking. How likely is it to be %s?" % (
        box[0].upper() + box[1:], a, cs[0], pl if a != 1 else sg, b, cs[1], pl if b != 1 else sg, sg, cs[0])
    ans = likely_word(p)
    e = "%d of the %d %s %s %s. " % (a, tot, pl, "is" if a == 1 else "are", cs[0])
    if p == 0:
        e += "There are none, so it cannot happen: it is <b>impossible</b>."
    elif p == 1:
        e += "Every one is %s, so it must happen: it is <b>certain</b>." % cs[0]
    elif p == F(1, 2):
        e += "That is exactly half, so it is <b>an even chance</b>."
    else:
        e += "That is %s half, so it is <b>%s</b>." % ("less than" if p < F(1, 2) else "more than", ans)
    return it4(q, ans, [w for w in WORDS5 if w != ans], e)


def ch_bag(R, lv):
    pl, sg, box = pick(R, THINGS)
    n = TIER(lv, 2, 3, 3, 4)
    cs = R.sample(COL, n)
    cnt = [R.randint(1, TIER(lv, 6, 9, 12, 15)) for _ in cs]
    tot = sum(cnt)
    i = R.randrange(n)
    form = TIER(lv, "f", "f", "fdp", "fdp")
    p = F(cnt[i], tot)
    desc = ", ".join("%d %s" % (c, col) for c, col in zip(cnt[:-1], cs[:-1])) + " and %d %s" % (cnt[-1], cs[-1])
    q = "%s holds %s %s. One is picked at random. What is the probability that it is %s?" % (box[0].upper() + box[1:], desc, pl, cs[i])
    other = tot - cnt[i]
    wrong = [frp(cnt[i], other) if other else frp(cnt[i], tot + 1), frp(other, tot), frp(cnt[i], tot + 10)]
    if p.denominator != tot:
        wrong.append(frp(cnt[i] + 1, tot))
    if "d" in form and R.random() < 0.4 and (100 * p).denominator == 1:
        ans = "%s%%" % (100 * p).numerator
        wrong = ["%d%%" % cnt[i], "%s%%" % ((100 * F(other, tot)).numerator if (100 * F(other, tot)).denominator == 1 else cnt[i] + 1), "%d%%" % (cnt[i] * 10 if cnt[i] * 10 != (100 * p).numerator else cnt[i] + 5)]
        e = "There are %d %s altogether and %d %s %s, so P = %d ÷ %d = <b>%s</b>." % (tot, pl, cnt[i], "is" if cnt[i] == 1 else "are", cs[i], cnt[i], tot, ans)
        return it4(q, ans, wrong, e)
    ans = fr(p)
    e = "There are %d %s altogether and %d %s %s, so P(%s) = %s%s." % (
        tot, pl, cnt[i], "is" if cnt[i] == 1 else "are", cs[i], cs[i], frp(cnt[i], tot), "" if p.denominator == tot else " = <b>%s</b>" % fr(p))
    if p.denominator == tot:
        e = e[:-1] + " (it cannot be simplified)."
    return it4(q, ans, [w for w in wrong if w != frp(p.numerator, p.denominator)], e)


DICE = [(6, "a normal six-sided dice"), (8, "an eight-sided dice numbered 1 to 8"), (10, "a ten-sided dice numbered 1 to 10"),
        (12, "a twelve-sided dice numbered 1 to 12"), (20, "a twenty-sided dice numbered 1 to 20")]


def ch_dice(R, lv):
    n, name = pick(R, DICE[:TIER(lv, 1, 2, 4, 5)])
    k = R.randrange(6)
    if k == 0:
        ev, ok = "an even number", [x for x in range(1, n + 1) if x % 2 == 0]
    elif k == 1:
        m = R.randint(2, max(2, n - 2))
        ev, ok = "a number greater than %d" % m, [x for x in range(m + 1, n + 1)]
    elif k == 2:
        m = pick(R, [3, 4, 5])
        ev, ok = "a multiple of %d" % m, [x for x in range(1, n + 1) if x % m == 0]
    elif k == 3:
        ev, ok = "a prime number", [x for x in range(2, n + 1) if all(x % d for d in range(2, x))]
    elif k == 4:
        m = R.randint(2, n - 1)
        ev, ok = "a number less than %d" % m, [x for x in range(1, m)]
    else:
        ev, ok = "a square number", [x for x in range(1, n + 1) if int(x ** 0.5) ** 2 == x]
    if not ok or len(ok) == n:
        return None
    p = F(len(ok), n)
    q = "%s is rolled once. What is the probability of rolling %s?" % (name[0].upper() + name[1:], ev)
    wrong = [frp(len(ok), n - len(ok)) if n - len(ok) else frp(1, n), frp(n - len(ok), n), frp(1, n) if len(ok) != 1 else frp(2, n), frp(len(ok) + 1, n)]
    wrong = [w for w in wrong if w != fr(p)]
    e = "The %s: %s. That is %d out of %d equally likely results, so P = %s%s." % (
        "numbers that work are" if len(ok) > 1 else "only number that works is", ", ".join(map(str, ok)), len(ok), n, frp(len(ok), n),
        "" if p.denominator == n else " = <b>%s</b>" % fr(p))
    return it4(q, fr(p), wrong, e)


def ch_spin(R, lv):
    n = pick(R, [4, 5, 6, 8, 10, 12])
    cs = R.sample(COL[:6], 3)
    a = R.randint(1, n - 2)
    b = R.randint(1, n - a - 1)
    c = n - a - b
    cnt = dict(zip(cs, [a, b, c]))
    k = R.randrange(3)
    col = cs[R.randrange(3)]
    if k == 0:
        p = F(cnt[col], n)
        q = "A spinner has %d equal sections: %d %s, %d %s and %d %s. What is the probability of landing on %s?" % (n, a, cs[0], b, cs[1], c, cs[2], col)
        ans = fr(p)
        wrong = [frp(cnt[col], n - cnt[col]), fr(1 - p), frp(1, n) if cnt[col] != 1 else frp(1, 3), frp(cnt[col], 3)]
        e = "%d of the %d equal sections %s %s, so P = %s%s." % (cnt[col], n, "is" if cnt[col] == 1 else "are", col, frp(cnt[col], n), "" if p.denominator == n else " = <b>%s</b>" % ans)
    elif k == 1:
        p = 1 - F(cnt[col], n)
        q = "A spinner has %d equal sections: %d %s, %d %s and %d %s. What is the probability of <b>not</b> landing on %s?" % (n, a, cs[0], b, cs[1], c, cs[2], col)
        ans = fr(p)
        wrong = [fr(1 - p), frp(n - cnt[col], cnt[col]), frp(cnt[col], n) if F(cnt[col], n) != 1 - p else frp(1, n), frp(n - cnt[col] - 1, n) if n - cnt[col] > 1 else frp(1, 2)]
        e = "%d section%s not %s, so P(not %s) = %s%s. (Or 1 − P(%s).)" % (n - cnt[col], " is" if n - cnt[col] == 1 else "s are", col, col, frp(n - cnt[col], n), "" if p.denominator == n else " = <b>%s</b>" % ans, col)
    else:
        times = pick(R, [20, 40, 50, 60, 80, 100, 120, 200, 300])
        if (times * cnt[col]) % n:
            return None
        ex = times * cnt[col] // n
        q = "A spinner has %d equal sections: %d %s, %d %s and %d %s. It is spun %d times. About how many times would you expect it to land on %s?" % (n, a, cs[0], b, cs[1], c, cs[2], times, col)
        ans = str(ex)
        wrong = [str(cnt[col]), str(times // n), str(times - ex), str(ex + times // n)]
        e = "P(%s) = %s. Expected number = %s × %d = <b>%d</b>." % (col, frp(cnt[col], n), frp(cnt[col], n), times, ex)
    return it4(q, ans, wrong, e)


def ch_scale(R, lv):
    """decimals and percentages on the 0-1 scale, complements"""
    k = R.randrange(3)
    if k == 0:
        p = F(R.randint(1, 19) * 5, 100)
        ev = pick(R, ["rain tomorrow", "a bus being late", "winning a raffle prize", "a seed sprouting", "a team winning", "a goal from a penalty kick"])
        q = "The probability of %s is %s. What is the probability that it does <b>not</b> happen?" % (ev, dec(float(p)))
        ans = dec(float(1 - p))
        wrong = [dec(float(p)), dec(float(1 - p) + 0.1) if 1 - p < F(9, 10) else dec(float(1 - p) - 0.1), dec(float(p) * 10) if p * 10 < 1 else "0.5" if p != F(1, 2) else "0.4", "1"]
        e = "The probabilities add up to 1, so 1 − %s = <b>%s</b>." % (dec(float(p)), ans)
    elif k == 1:
        pc = R.randint(1, 19) * 5
        ev = pick(R, ["a storm", "frost", "a sunny day", "showers", "strong winds"])
        q = "The forecast says there is a %d%% chance of %s. Which word best describes this chance?" % (pc, ev)
        ans = likely_word(F(pc, 100))
        e = "%d%% is %s 50%%, so it is <b>%s</b>." % (pc, "less than" if pc < 50 else "more than" if pc > 50 else "equal to", ans)
        return it4(q, ans, [w for w in WORDS5 if w != ans], e)
    else:
        a, b = R.sample(range(5, 100, 5), 2)
        p, pp = F(a, 100), F(b, 100)
        forms = [("%d%%" % a, p), (dec(float(pp)), pp)]
        c1 = R.randint(1, 9)
        d1 = R.randint(c1 + 1, 10)
        forms.append((frp(c1, d1), F(c1, d1)))
        if len({v for _, v in forms}) < 3:
            return None
        best = max(forms, key=lambda t: t[1])
        q = "Which of these probabilities shows the event that is <b>most</b> likely to happen: %s, %s or %s?" % tuple(f for f, _ in forms)
        ans = best[0]
        wrong = [f for f, v in forms if f != ans] + ["They are all equally likely"]
        e = "Write each as a percentage: %s. The biggest is <b>%s</b>." % (", ".join("%s = %s%%" % (f, dec(float(v) * 100, 1)) for f, v in forms), ans)
        return it4(q, ans, wrong, e)
    return it4(q, ans, wrong, e)


def ch_two(R, lv):
    """two events (Years 7-9): two dice sums, coins, menus"""
    k = R.randrange(3)
    if k == 0:
        s = R.randint(2, 12)
        ways = [(a, b) for a in range(1, 7) for b in range(1, 7) if a + b == s]
        p = F(len(ways), 36)
        q = "Two normal six-sided dice are rolled and the numbers are added. What is the probability that the total is %d?" % s
        wrong = [frp(1, 11), frp(len(ways), 12), frp(1, 6) if p != F(1, 6) else frp(1, 12), frp(len(ways) + 1, 36)]
        e = "There are 6 × 6 = 36 equally likely results. Total %d comes from %s: %d ways, so P = %s%s." % (
            s, ", ".join("%d + %d" % w for w in ways), len(ways), frp(len(ways), 36), "" if p.denominator == 36 else " = <b>%s</b>" % fr(p))
        return it4(q, fr(p), [w for w in wrong if w != fr(p)], e)
    if k == 1:
        n = R.randint(2, 4)
        h = R.randint(0, n)
        from math import comb
        p = F(comb(n, h), 2 ** n)
        word = {0: "no heads", n: "all heads"}.get(h, "exactly %d head%s" % (h, "" if h == 1 else "s"))
        q = "%d fair coins are tossed. What is the probability of getting %s?" % (n, word)
        wrong = [frp(1, n + 1), frp(h if h else 1, n), frp(1, 2) if p != F(1, 2) else frp(1, 4), frp(comb(n, h) + 1, 2 ** n)]
        e = "There are 2<sup>%d</sup> = %d equally likely results and %d of them give %s, so P = %s%s." % (
            n, 2 ** n, comb(n, h), word, frp(comb(n, h), 2 ** n), "" if p.denominator == 2 ** n else " = <b>%s</b>" % fr(p))
        return it4(q, fr(p), [w for w in wrong if w != fr(p)], e)
    a, b = R.randint(2, 6), R.randint(2, 6)
    menu = pick(R, [("mains", "desserts", "meal"), ("shirts", "pairs of shorts", "outfit"), ("breads", "fillings", "sandwich"), ("bikes", "helmets", "bike-and-helmet choice")])
    q = "A café offers %d %s and %d %s. How many different %s of one of each are possible?" % (a, menu[0], b, menu[1], _pl(menu[2])) if menu[2] in ("meal", "sandwich") else \
        "%s has %d %s and %d %s. How many different %s can be made by choosing one of each?" % (pick(R, NAMES), a, menu[0], b, menu[1], _pl(menu[2]))
    ans = str(a * b)
    e = "Each of the %d %s can go with each of the %d %s: %d × %d = <b>%d</b>." % (a, menu[0], b, menu[1], a, b, a * b)
    return it4(q, ans, [str(a + b), str(a * b + a), str(a * b - 1) if a * b > 4 else str(a * b + b)], e)


def ch_exp(R, lv):
    """experimental probability from a results table"""
    cs = R.sample(COL[:6], 3)
    cnt = [R.randint(3, 30) for _ in cs]
    tot = sum(cnt)
    i = R.randrange(3)
    tab = "<table class='sn-table'><tr><th>Colour</th><th>Times</th></tr>%s</table>" % "".join("<tr><td>%s</td><td>%d</td></tr>" % (c[0].upper() + c[1:], n) for c, n in zip(cs, cnt))
    k = R.randrange(2)
    if k == 0:
        p = F(cnt[i], tot)
        q = "A spinner was spun %d times. The results are in the table.%s What is the experimental probability of %s?" % (tot, tab, cs[i])
        wrong = [frp(cnt[i], 3), frp(1, 3), frp(cnt[i], tot - cnt[i]), frp(tot - cnt[i], tot)]
        e = "%s came up %d times out of %d, so the experimental probability is %s%s." % (cs[i][0].upper() + cs[i][1:], cnt[i], tot, frp(cnt[i], tot),
                                                                                       "" if p.denominator == tot else " = <b>%s</b>" % fr(p))
        return it4(q, fr(p), [w for w in wrong if w != fr(p)], e)
    more = pick(R, [100, 200, 300, 400, 500, 1000])
    if (more * cnt[i]) % tot:
        return None
    ex = more * cnt[i] // tot
    q = "A spinner was spun %d times. The results are in the table.%s If it is spun %d times, about how many times would you expect %s?" % (tot, tab, more, cs[i])
    e = "%s happened %s of the time. %s × %d = <b>%d</b>." % (cs[i][0].upper() + cs[i][1:], frp(cnt[i], tot), frp(cnt[i], tot), more, ex)
    return it4(q, str(ex), [str(cnt[i]), str(more // 3), str(ex + cnt[i])], e)


def chance(G):
    sets = G.sets([(3, ch_words), (4, ch_bag), (3, ch_dice), (3, ch_spin), (2, ch_scale), (2, ch_two), (2, ch_exp)])
    body = lesson(
        "<p>Chance can be described with words (<b>impossible, unlikely, an even chance, likely, certain</b>) or with a number from 0 to 1. "
        "0 means impossible and 1 means certain.</p>"
        "<p>When all results are equally likely, probability = number of results that work ÷ total number of results. "
        "The probability that something does <b>not</b> happen is 1 minus the probability that it does.</p>",
        [("A bag has 3 red and 5 blue marbles. P(red)?", ["There are 3 + 5 = 8 marbles.", "3 are red."], "3/8"),
         ("P(rain) = 0.35. P(no rain)?", ["Probabilities add to 1.", "1 − 0.35 = 0.65."], "0.65")],
        ["Dividing by the number of <b>other</b> results instead of the total (3/5 instead of 3/8).",
         "Thinking a total of 7 with two dice is as likely as a total of 12.",
         "Forgetting to simplify, or calling 50% ‘likely’ instead of ‘an even chance’."])
    return dict(short="Chance", title="NAPLAN Numeracy: Chance and Probability",
                meta="NAPLAN numeracy practice: 1000 chance questions with likelihood words, probability as a fraction, decimal or percentage, dice, spinners, coins and experiments, with answers explained.",
                kb="Probability = ways it works ÷ all ways",
                ks="0 is impossible and 1 is certain. The probability that something does not happen is 1 minus the probability that it does.",
                std="Describe the likelihood of events; represent probabilities as fractions, decimals and percentages from 0 to 1; list sample spaces for one- and two-step experiments; compare expected and experimental results",
                body=body, sets=sets,
                faq=[("What does ‘an even chance’ mean?", "It means the event is as likely to happen as not to happen: a probability of 1/2, 0.5 or 50%."),
                     ("Why is a total of 7 the most likely with two dice?", "Six of the 36 results add to 7 (1 + 6, 2 + 5, 3 + 4, 4 + 3, 5 + 2, 6 + 1), more than any other total."),
                     ("Is experimental probability the same as theoretical probability?", "Not always. Results from a few trials can differ a lot; with many trials they usually get close.")])


# ============================================================ money and financial maths
ITEMS = [("a pie", 450, 750), ("a sausage roll", 300, 550), ("a bottle of water", 250, 450), ("a sandwich", 600, 1050), ("a muffin", 350, 600),
         ("a notebook", 200, 500), ("a pen", 150, 350), ("a footy", 1800, 4500), ("a hat", 1500, 3000), ("a book", 1200, 2500),
         ("a ticket", 900, 2200), ("an ice-cream", 300, 650), ("a smoothie", 550, 900), ("a pack of stickers", 200, 450), ("a towel", 1500, 3500),
         ("a cricket ball", 1200, 2800), ("a kite", 1400, 3200), ("a puzzle", 1500, 3500), ("a plant", 600, 1800), ("a magazine", 700, 1300)]
COINS = [(5, "5c"), (10, "10c"), (20, "20c"), (50, "50c"), (100, "$1"), (200, "$2")]


def five(R, lo, hi):
    return R.randrange(lo // 5, hi // 5 + 1) * 5


def mo_change(R, lv):
    n = TIER(lv, 1, 2, 2, 3)
    its = R.sample(ITEMS, n)
    qty = [R.randint(1, TIER(lv, 1, 3, 4, 5)) for _ in its]
    pr = [five(R, lo, hi) for _, lo, hi in its]
    tot = sum(a * b for a, b in zip(qty, pr))
    note = next((x for x in (500, 1000, 2000, 5000, 10000) if x > tot), None)
    if not note:
        return None
    def one(nm, q, p):
        noun = nm.split(" ", 1)[1]
        pl = noun if noun.endswith("s") else (noun[:-1] + "ies" if noun.endswith("y") and noun[-2] not in "aeiou" else noun + ("es" if noun.endswith(("ch", "sh")) else "s"))
        if q == 1:
            return "%s for %s" % (nm, money(p))
        return "%d %s at %s each" % (q, pl if " of " not in noun else nm.replace("a ", "", 1).replace("pack", "packs", 1), money(p))
    parts = [one(i[0], q, p) for i, q, p in zip(its, qty, pr)]
    lst = parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]
    nm = pick(R, NAMES)
    q = "%s buys %s. %s pays with a %s note. How much change should %s get?" % (nm, lst, she(nm).capitalize(), money(note), she(nm))
    ch = note - tot
    e = "Total: %s = %s. Change: %s − %s = <b>%s</b>." % (" + ".join(money(a * b) for a, b in zip(qty, pr)), money(tot), money(note), money(tot), money(ch))
    wrong = [money(tot), money(ch + 100), money(abs(ch - 100)) if ch != 100 else money(ch + 50), money(note - pr[0] * qty[0]) if n > 1 else money(ch + 10)]
    return it4(q, money(ch), wrong, e)


def mo_coins(R, lv):
    k = R.randint(3, TIER(lv, 4, 6, 8, 9))
    cs = [pick(R, COINS) for _ in range(k)]
    tot = sum(c for c, _ in cs)
    cs.sort(key=lambda c: -c[0])
    q = "%s has these coins: %s. How much money is that?" % (pick(R, NAMES), ", ".join(n for _, n in cs))
    wrong = [money(tot + 10), money(tot - 5) if tot > 5 else money(tot + 20), money(sum(1 for _ in cs) * 100), money(tot + 100)]
    e = "Add the coins from the largest: %s = <b>%s</b>." % (" + ".join(n for _, n in cs), money(tot))
    return it4(q, money(tot), wrong, e)


def mo_round(R, lv):
    c = R.randint(101, 4999)
    if c % 5 == 0:
        return None
    r = int(5 * round(c / 5.0))
    q = "In Australia there are no one-cent or two-cent coins, so cash totals are rounded to the nearest 5 cents. A cash total is %s. How much is paid?" % money(c)
    e = "The last digit is %d. %s rounds to <b>%s</b> (1, 2 → 0; 3, 4, 6, 7 → 5; 8, 9 → next 10)." % (c % 10, money(c), money(r))
    return it4(q, money(r), [money(r + 5), money(r - 5), money(c - c % 10 if r != c - c % 10 else c - c % 10 + 10)], e)


def mo_best(R, lv):
    g = pick(R, [("rice", "kg", 1000, "g"), ("cereal", "g", 100, "g"), ("juice", "L", 1000, "mL"), ("pasta", "g", 100, "g"), ("dog food", "kg", 1000, "g")])
    s1, s2 = pick(R, [(500, 750), (250, 400), (300, 500), (600, 1000), (1000, 1500), (2000, 3000), (400, 600)])
    u = F(R.randint(30, 160), 100) if g[2] == 100 else F(R.randint(150, 900), 100)
    p1 = int(u * s1 / g[2] * 100)
    p2 = int(u * s2 / g[2] * 100 * F(R.choice([85, 90, 95, 105, 110, 120]), 100))
    p1 -= p1 % 5
    p2 -= p2 % 5
    per = g[2]
    v1, v2 = F(p1 * per, s1), F(p2 * per, s2)
    if v1 == v2:
        return None
    unit = "%d %s" % (per, g[3]) if per == 100 else ("1 kg" if g[3] == "g" else "1 L")
    q = "Which is the better buy: %d %s of %s for %s, or %d %s of %s for %s?" % (s1, g[3], g[0], money(p1), s2, g[3], g[0], money(p2))
    best = "%d %s for %s" % ((s1, g[3], money(p1)) if v1 < v2 else (s2, g[3], money(p2)))
    other = "%d %s for %s" % ((s2, g[3], money(p2)) if v1 < v2 else (s1, g[3], money(p1)))
    e = "Cost of %s: %s and %s. The cheaper is <b>%s</b>." % (unit, money(round(v1)), money(round(v2)), best)
    if round(v1) == round(v2):
        return None
    return it4(q, best, [other, "They are the same value", "The one with the lower price"], e)


def mo_pct(R, lv):
    k = R.randrange(4) if lv > 0.3 else R.randrange(2)
    p = five(R, 1000, 30000) if lv > 0.4 else R.randrange(2, 60) * 100
    if k == 0:
        d = pick(R, [10, 20, 25, 50, 30, 15, 40, 5])
        cut = p * d // 100
        if p * d % 100:
            return None
        q = "A %s costs %s. It is on sale with %d%% off. What is the sale price?" % (pick(R, ["jacket", "scooter", "game", "skateboard", "backpack", "lamp"]), money(p), d, )
        e = "%d%% of %s = %s. %s − %s = <b>%s</b>." % (d, money(p), money(cut), money(p), money(cut), money(p - cut))
        return it4(q, money(p - cut), [money(cut), money(p - d * 100), money(p + cut)], e)
    if k == 1:
        q = "A price of %s does not include GST. GST is 10%%. What is the price including GST?" % money(p)
        g = p // 10
        if p % 10:
            return None
        e = "10%% of %s = %s. %s + %s = <b>%s</b>." % (money(p), money(g), money(p), money(g), money(p + g))
        return it4(q, money(p + g), [money(g), money(p - g), money(p + 1000)], e)
    if k == 2:
        pr = R.randint(10, 200) * 100
        r = pick(R, [2, 3, 4, 5, 6])
        t = R.randint(2, 5)
        i = pr * r * t // 100
        q = "%s is invested at %d%% per year simple interest for %d years. How much interest is earned?" % (money(pr), r, t)
        e = "I = P × r × t = %s × %d%% × %d = <b>%s</b>." % (money(pr), r, t, money(i))
        return it4(q, money(i), [money(pr * r // 100), money(pr + i), money(i * 2)], e)
    w = R.randint(15, 60) * 100
    s = pick(R, [10, 20, 25, 30])
    weeks = R.randint(4, 20)
    q = "%s earns %s a week and saves %d%% of it. How much does %s save in %d weeks?" % (pick(R, NAMES), money(w), s, "this person", weeks)
    sv = w * s // 100 * weeks
    if w * s % 100:
        return None
    e = "%d%% of %s = %s a week. %s × %d = <b>%s</b>." % (s, money(w), money(w * s // 100), money(w * s // 100), weeks, money(sv))
    return it4(q, money(sv), [money(w * s // 100), money(w * weeks), money(sv + w)], e)


def _pl(w):
    if w.startswith("bottle of "):
        return "bottles of " + w[10:]
    return w + ("es" if re.search(r"(ch|sh|s|x)$", w) else "s")


def mo_unit(R, lv):
    nm, lo, hi = pick(R, ITEMS)
    n = R.randint(2, TIER(lv, 5, 8, 12, 24))
    p = five(R, lo, hi)
    k = R.randrange(2)
    plural = _pl(nm.split(" ", 1)[1])
    if k == 0:
        q = "One %s costs %s. How much do %d %s cost?" % (nm.split(" ", 1)[1], money(p), n, plural)
        e = "%d × %s = <b>%s</b>." % (n, money(p), money(n * p))
        return it4(q, money(n * p), [money(n * p + p), money(n * p - p), money(p + n * 100)], e)
    q = "%d %s cost %s altogether. How much does one cost?" % (n, plural, money(n * p))
    e = "%s ÷ %d = <b>%s</b>." % (money(n * p), n, money(p))
    return it4(q, money(p), [money(p + 10), money(p * 2), money(n * p - p)], e)


def money_unit(G):
    sets = G.sets([(4, mo_change), (2, mo_coins), (1, mo_round), (2, mo_best), (3, mo_pct), (2, mo_unit)])
    body = lesson(
        "<p>Australian money uses dollars and cents: $1 = 100c. There are 5c, 10c, 20c, 50c, $1 and $2 coins, so cash totals are rounded "
        "to the nearest 5 cents. To find change, add the prices and subtract from the amount paid, or count on.</p>"
        "<p>For a <b>best buy</b>, find the cost of the same amount (for example 100 g or 1 kg) for each pack. "
        "Discounts and GST are percentages: 10% GST means adding one-tenth of the price.</p>",
        [("2 pies at $4.50, pay with $20", ["2 × $4.50 = $9.00.", "$20 − $9 = $11."], "$11"),
         ("$80 jacket with 25% off", ["25% of $80 = $20.", "$80 − $20 = $60."], "$60")],
        ["Giving the total instead of the change.",
         "Comparing pack prices instead of the price for the same amount.",
         "Taking the discount but forgetting to subtract it from the price."])
    return dict(short="Money and Financial Maths", title="NAPLAN Numeracy: Money and Financial Maths",
                meta="NAPLAN numeracy practice: 1000 money questions on change, Australian coins and rounding to 5c, best buys, discounts, GST, simple interest and saving, with worked answers.",
                kb="Add the prices, then subtract from the amount paid",
                ks="Compare best buys for the same amount. Find the percentage first, then add it (GST) or take it away (discount).",
                std="Solve problems with money including change, rounding cash amounts, best buys, percentage discounts, GST and simple interest; create simple financial plans",
                body=body, sets=sets,
                faq=[("Why are cash totals rounded?", "Australia stopped using one-cent and two-cent coins in 1992, so cash totals are rounded to the nearest 5 cents. Card payments are not rounded."),
                     ("How do I add GST?", "GST is 10%, so add one-tenth of the price: $40 + $4 = $44."),
                     ("What is simple interest?", "Interest worked out on the original amount only: I = P × r × t, where r is the rate per year and t is the number of years.")])


# ============================================================ time and timetables
def t12(m):
    """minutes after midnight -> 9:05 am"""
    h, mi = divmod(m % 1440, 60)
    ap = "am" if h < 12 else "pm"
    h = h % 12 or 12
    return "%d:%02d %s" % (h, mi, ap)


def t24(m):
    h, mi = divmod(m % 1440, 60)
    return "%02d:%02d" % (h, mi)


def dur(m):
    h, mi = divmod(m, 60)
    if h and mi:
        return "%d hour%s %d minute%s" % (h, "" if h == 1 else "s", mi, "" if mi == 1 else "s")
    if h:
        return "%d hour%s" % (h, "" if h == 1 else "s")
    return "%d minute%s" % (mi, "" if mi == 1 else "s")


ACTS = ["a movie", "a footy match", "a swimming lesson", "a school excursion", "a car trip", "a concert", "a cricket game", "a bushwalk", "a flight", "a train trip"]


def ti_elapsed(R, lv):
    st = R.randrange(6 * 12, 21 * 12) * 5
    d = R.randrange(TIER(lv, 3, 5, 8, 10), TIER(lv, 12, 30, 60, 90)) * 5
    if st + d > 23 * 60 + 55:
        return None
    use24 = lv > 0.5 and R.random() < 0.4
    f = t24 if use24 else t12
    k = R.randrange(2)
    if k == 0:
        q = "%s starts at %s and finishes at %s. How long does it last?" % (pick(R, ACTS)[0].upper() + pick(R, ACTS)[1:], f(st), f(st + d))
        q = "%s starts at %s and finishes at %s. How long does it last?" % (pick(R, ["The movie", "The match", "The lesson", "The concert", "The flight", "The trip"]), f(st), f(st + d))
        bad = abs((st + d) // 60 * 100 + (st + d) % 60 - (st // 60 * 100 + st % 60))
        wrong = [dur(d + 40) if d % 60 + 40 < 60 else dur(d - 40) if d > 40 else dur(d + 60), dur(d + 60), dur(abs(d - 10)) if d > 10 else dur(d + 10), dur(bad) if bad != d and 0 < bad < 24 * 60 else dur(d + 5)]
        e = "Count on from %s to %s: %s." % (f(st), f(st + d), "<b>%s</b>" % dur(d))
        return it4(q, dur(d), [w for w in wrong if w != dur(d)], e)
    q = "%s leaves at %s. The trip takes %s. What time does %s arrive?" % (pick(R, NAMES), f(st), dur(d), "the person")
    q = q.replace("the person", "they")
    e = "%s + %s = <b>%s</b>." % (f(st), dur(d), f(st + d))
    return it4(q, f(st + d), [f(st + d + 40), f(st + d - 10), f(st + d + 60)], e)


def ti_convert(R, lv):
    k = R.randrange(3)
    m = R.randrange(0, 288) * 5
    if k == 0:
        q = "What is %s written in 24-hour time?" % t12(m)
        wrong = [t24(m + 720) if m < 720 else t24(m - 720), "%02d:%02d" % ((m // 60) % 12 or 12, m % 60) if (m // 60) % 12 != m // 60 else t24(m + 60), t24(m + 120)]
        e = "%s. <b>%s</b>." % ("Add 12 to the hours after midday" if m >= 720 else "Morning times keep their hours (12 am becomes 00)", t24(m))
        return it4(q, t24(m), wrong, e)
    if k == 1:
        q = "What is %s in 12-hour time?" % t24(m)
        wrong = [t12(m + 720), t12(m + 60), t12(m - 120)]
        e = "%s → <b>%s</b>." % (t24(m), t12(m))
        return it4(q, t12(m), wrong, e)
    a = R.randint(70, 400)
    q = "How many hours and minutes is %d minutes?" % a
    wrong = [dur(a // 100 * 60 + a % 100) if a % 100 < 60 and a // 100 * 60 + a % 100 != a else dur(a + 10), dur(a + 60), dur(a - 10)]
    e = "%d ÷ 60 = %d remainder %d, so <b>%s</b>." % (a, a // 60, a % 60, dur(a))
    return it4(q, dur(a), wrong, e)


STOPS = ["Central", "Town Hall", "Museum", "Beach Rd", "Hospital", "Showgrounds", "Library", "Uni", "Station St", "Park Ave", "Airport", "Harbour"]


def ti_table(R, lv):
    stops = R.sample(STOPS, 4)
    gaps = [R.randrange(1, 5) * 5 + R.choice([0, 2, 3]) for _ in range(3)]
    starts = sorted(R.sample(range(6 * 12, 18 * 12), 3))
    starts = [s * 5 for s in starts]
    if any(b - a < 15 for a, b in zip(starts, starts[1:])):
        return None
    times = [[s + sum(gaps[:i]) for i in range(4)] for s in starts]
    tab = "<table class='sn-table'><tr><th>Stop</th>%s</tr>%s</table>" % ("".join("<th>Bus %d</th>" % (i + 1) for i in range(3)),
                                                                         "".join("<tr><td>%s</td>%s</tr>" % (st, "".join("<td>%s</td>" % t24(times[b][i]) for b in range(3))) for i, st in enumerate(stops)))
    k = R.randrange(3)
    if k == 0:
        b = R.randrange(3)
        i, j = sorted(R.sample(range(4), 2))
        d = times[b][j] - times[b][i]
        q = "Use the bus timetable.%s How long does Bus %d take from %s to %s?" % (tab, b + 1, stops[i], stops[j])
        e = "%s − %s = <b>%s</b>." % (t24(times[b][j]), t24(times[b][i]), dur(d))
        return it4(q, dur(d), [dur(d + 5), dur(d + 10) if d > 5 else dur(d + 15), dur(abs(d - 3)) if d > 3 else dur(d + 2), dur(sum(gaps))], e)
    if k == 1:
        j = R.randrange(1, 4)
        b = R.randrange(3)
        need = times[b][j] + R.randint(1, 10)
        if b < 2 and need >= times[b + 1][j]:
            return None
        q = "Use the bus timetable.%s %s must be at %s by %s. Which is the latest bus %s can catch?" % (tab, "Sam", stops[j], t24(need), "Sam")
        q = q.replace("Sam", pick(R, NAMES))
        nm = q.split("by ")[0]
        ans = "Bus %d" % (b + 1)
        e = "Bus %d reaches %s at %s, before %s. %s." % (b + 1, stops[j], t24(times[b][j]), t24(need), "The next bus arrives too late" if b < 2 else "It is the last bus")
        return it4(q, ans, ["Bus %d" % (x + 1) for x in range(3) if x != b] + ["None of the buses"], e)
    b = R.randrange(3)
    i = R.randrange(4)
    q = "Use the bus timetable.%s At what time does Bus %d reach %s? Give the time in 12-hour time." % (tab, b + 1, stops[i])
    return it4(q, t12(times[b][i]), [t12(times[b][i] + 720) if times[b][i] < 720 else t12(times[b][i] - 720), t12(times[(b + 1) % 3][i]), t12(times[b][(i + 1) % 4])],
               "Read across from %s to the Bus %d column: %s, which is <b>%s</b>." % (stops[i], b + 1, t24(times[b][i]), t12(times[b][i])))


DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MONTHS = [("January", 31), ("February", 28), ("March", 31), ("April", 30), ("May", 31), ("June", 30), ("July", 31), ("August", 31),
          ("September", 30), ("October", 31), ("November", 30), ("December", 31)]


def ti_cal(R, lv):
    k = R.randrange(3)
    if k == 0:
        d0 = R.randrange(7)
        n = R.randint(3, TIER(lv, 14, 30, 60, 100))
        q = "Today is %s. What day of the week will it be in %d days?" % (DAYS[d0], n)
        ans = DAYS[(d0 + n) % 7]
        e = "%d = %d weeks and %d day%s. %d day%s after %s is <b>%s</b>." % (n, n // 7, n % 7, "" if n % 7 == 1 else "s", n % 7, "" if n % 7 == 1 else "s", DAYS[d0], ans)
        return it4(q, ans, [DAYS[(d0 + n + 1) % 7], DAYS[(d0 + n - 1) % 7], DAYS[(d0 + n + 2) % 7]], e)
    if k == 1:
        mi = R.randrange(12)
        mn, ml = MONTHS[mi]
        d = R.randint(10, ml)
        n = R.randint(ml - d + 1, ml - d + 25)
        nmn, nml = MONTHS[(mi + 1) % 12]
        nd = d + n - ml
        if nd > nml:
            return None
        q = "It is %d %s (not a leap year). What is the date %d days later?" % (d, mn, n)
        ans = "%d %s" % (nd, nmn)
        e = "%s has %d days. %d − %d = %d days to the end of %s, then %d more days: <b>%s</b>." % (mn, ml, ml, d, ml - d, mn, nd, ans)
        return it4(q, ans, ["%d %s" % (nd + 1 if nd < nml else nd - 1, nmn), "%d %s" % (d + n - 30 if d + n - 30 != nd and 0 < d + n - 30 <= nml else nd + 2, nmn), "%d %s" % (min(d + n, 31) if d + n <= 31 else nd, mn if d + n <= ml else MONTHS[(mi + 2) % 12][0])], e)
    zones = [("Perth", 0), ("Adelaide", 90), ("Darwin", 90), ("Brisbane", 120), ("Sydney", 120), ("Melbourne", 120), ("Hobart", 120)]
    a, b = R.sample(zones, 2)
    if a[1] == b[1]:
        return None
    m = R.randrange(6 * 12, 22 * 12) * 5
    q = "In June (no daylight saving), it is %s in %s. What time is it in %s? (Perth is 2 hours behind Sydney and Adelaide is half an hour behind Sydney.)" % (t12(m), a[0], b[0])
    ans = t12(m + b[1] - a[1])
    e = "%s is %s %s, so the time is <b>%s</b>." % (b[0], dur(abs(b[1] - a[1])), "ahead of " + a[0] if b[1] > a[1] else "behind " + a[0], ans)
    return it4(q, ans, [t12(m - b[1] + a[1]), t12(m), t12(m + b[1] - a[1] + 60)], e)


def time_unit(G):
    sets = G.sets([(4, ti_elapsed), (3, ti_convert), (3, ti_table), (2, ti_cal)])
    body = lesson(
        "<p>An hour has 60 minutes, so do not subtract times like ordinary numbers. Count on: from the start to the next o’clock, then whole hours, "
        "then the minutes left. 24-hour time keeps counting after midday: 3:45 pm is 15:45.</p>"
        "<p>To read a timetable, find the row for the stop and the column for the bus or train. Western Australia is 2 hours behind the eastern states, "
        "and South Australia and the Northern Territory are half an hour behind (when there is no daylight saving).</p>",
        [("9:45 am to 11:20 am", ["9:45 to 10:00 is 15 minutes.", "10:00 to 11:20 is 1 hour 20 minutes."], "1 hour 35 minutes"),
         ("7:30 pm in 24-hour time", ["After midday, add 12 to the hours.", "7 + 12 = 19."], "19:30")],
        ["Subtracting 9:45 from 11:20 to get 1 hour 75 minutes.",
         "Writing 7:30 pm as 07:30 in 24-hour time.",
         "Reading the wrong column of a timetable."])
    return dict(short="Time and Timetables", title="NAPLAN Numeracy: Time, Timetables and Calendars",
                meta="NAPLAN numeracy practice: 1000 time questions on elapsed time, am and pm, 24-hour time, bus timetables, calendars and Australian time zones, with answers explained.",
                kb="Count on: an hour has 60 minutes, not 100",
                ks="Add 12 to the hours after midday for 24-hour time. Read timetables row by row and column by column.",
                std="Convert between 12- and 24-hour time; calculate elapsed time; interpret timetables and calendars; solve problems involving Australian time zones",
                body=body, sets=sets,
                faq=[("How do I find how long something takes?", "Count on from the start time to the next o’clock, then add the whole hours and the minutes left."),
                     ("What is midnight in 24-hour time?", "00:00. Midday is 12:00, and 1:00 pm is 13:00."),
                     ("Why are Perth clocks behind Sydney?", "Western Australia is further west, so the sun rises later there. Without daylight saving, Perth is 2 hours behind Sydney.")])


# ============================================================ equations, indices and expressions (Years 7-9)
LET = ["x", "y", "n", "a", "m", "p", "k", "t"]


def lin(a, b, v):
    s = ("" if a == 1 else M if a == -1 else sn(a)) + v
    if b:
        s += " %s %s" % ("+" if b > 0 else M, comma(abs(b)))
    return s


def eq_solve(R, lv):
    v = pick(R, LET)
    x = R.randint(-6 if lv > 0.4 else 1, TIER(lv, 10, 12, 15, 20))
    k = TIER(lv, 0, 1, 2, 3)
    k = R.randint(0, k)
    if k == 0:
        a = R.randint(2, 9)
        b = R.randint(1, 20) * R.choice([1, -1] if lv > 0.3 else [1])
        c = a * x + b
        q = "Solve %s = %s." % (lin(a, b, v), sn(c))
        e = "%s %s on both sides: %s%s = %s. Divide by %d: %s = <b>%s</b>." % ("Subtract" if b > 0 else "Add", comma(abs(b)), a, v, sn(c - b), a, v, sn(x))
        wrong = [sn(F(c + b, a)), sn(c - b), sn(F(c, a)) if F(c, a) != x else sn(x + 1), sn(-x) if x else "1"]
    elif k == 1:
        a = R.randint(2, 6)
        b = R.randint(1, 9) * R.choice([1, -1])
        c = a * (x + b)
        q = "Solve %d(%s) = %s." % (a, lin(1, b, v), sn(c))
        e = "Divide by %d: %s = %s. Then %s = <b>%s</b>." % (a, lin(1, b, v), sn(F(c, a)), v, sn(x))
        wrong = [sn(F(c - b, a)), sn(c - b), sn(F(c, a) + b), sn(x + 2)]
    elif k == 2:
        a, c = R.sample(range(2, 10), 2)
        if a < c:
            a, c = c, a
        b = R.randint(-15, 15)
        d = (a - c) * x + b
        q = "Solve %s = %s." % (lin(a, b, v), lin(c, d, v))
        e = "Subtract %d%s from both sides: %s = %s. So %s = <b>%s</b>." % (c, v, lin(a - c, b, v), sn(d), v, sn(x))
        wrong = [sn(F(d - b, a + c)) if F(d - b, a + c) != x else sn(x - 1), sn(F(d + b, a - c)) if F(d + b, a - c) != x else sn(x + 3), sn(-x) if x else "2", sn(x + 1)]
    else:
        d = R.randint(2, 6)
        b = R.randint(1, 10)
        c = R.randint(1, 12)
        y = (c - b) * d
        q = "Solve %s = %s." % ("<span class='fr'><span class='fn'>%s</span><span class='fd'>%d</span></span> + %d" % (v, d, b), sn(c))
        e = "Subtract %d: %s ÷ %d = %s. Multiply by %d: %s = <b>%s</b>." % (b, v, d, sn(c - b), d, v, sn(y))
        x = y
        wrong = [sn(c * d - b), sn(F(c - b, d)), sn((c + b) * d), sn(y + d)]
    return it4(q, "%s = %s" % (v, sn(x)), ["%s = %s" % (v, w) for w in wrong if w != sn(x)], e)


def eq_sub(R, lv):
    a, b = R.randint(-6 if lv > 0.3 else 1, 9), R.randint(-6 if lv > 0.5 else 1, 9)
    p, q2 = R.randint(2, 7), R.randint(1, 6)
    k = R.randrange(3)
    if k == 0:
        val = p * a + q2 * b
        ex = "%da + %db" % (p, q2)
        e = "%d × %s + %d × %s = %s + %s = <b>%s</b>." % (p, "(%s)" % sn(a) if a < 0 else a, q2, "(%s)" % sn(b) if b < 0 else b, sn(p * a), "(%s)" % sn(q2 * b) if q2 * b < 0 else sn(q2 * b), sn(val))
        wrong = [sn(p + a + q2 + b), sn(p * a - q2 * b), sn(int(str(p) + str(abs(a))) + q2 * b) if a > 0 else sn(val + 2), sn(val + p)]
    elif k == 1:
        val = a * a + q2 * b
        ex = "a<sup>2</sup> + %db" % q2
        e = "%s<sup>2</sup> = %d, and %d × %s = %s. Total <b>%s</b>." % ("(%s)" % sn(a) if a < 0 else a, a * a, q2, "(%s)" % sn(b) if b < 0 else b, sn(q2 * b), sn(val))
        wrong = [sn(2 * a + q2 * b), sn(-a * a + q2 * b) if a else sn(val + 1), sn(a * a + q2 + b), sn(val - 2)]
    else:
        val = p * (a - b)
        ex = "%d(a %s b)" % (p, M)
        e = "a − b = %s − %s = %s. %d × %s = <b>%s</b>." % (sn(a), "(%s)" % sn(b) if b < 0 else b, sn(a - b), p, "(%s)" % sn(a - b) if a - b < 0 else sn(a - b), sn(val))
        wrong = [sn(p * a - b), sn(p * (a + b)), sn(p + a - b), sn(val + p)]
    qq = "What is the value of %s when a = %s and b = %s?" % (ex, sn(a), sn(b))
    return it4(qq, sn(val), [w for w in wrong if w != sn(val)], e)


def sup(n):
    return "<sup>%s</sup>" % sn(n)


def eq_index(R, lv):
    v = pick(R, ["x", "a", "m", "y", "k"])
    k = R.randrange(TIER(lv, 2, 3, 5, 6))
    m, n = R.randint(2, 9), R.randint(2, 8)
    if k == 0:
        q = "Simplify %s%s × %s%s." % (v, sup(m), v, sup(n))
        ans, w = v + sup(m + n), [v + sup(m * n), "2" + v + sup(m + n), v + sup(abs(m - n)) if m != n else v + sup(m + n + 1)]
        e = "Same base, multiply: add the indices. %d + %d = %d, so <b>%s</b>." % (m, n, m + n, ans)
    elif k == 1:
        if m <= n:
            m, n = n + R.randint(1, 4), m
        q = "Simplify %s%s ÷ %s%s." % (v, sup(m), v, sup(n))
        ans, w = v + sup(m - n), [v + sup(m + n), v + sup(F(m, n)) if m % n else v + sup(m - n + 1), "1" if m != n else v]
        if m % n == 0:
            w[1] = v + sup(m // n)
        e = "Same base, divide: subtract the indices. %d − %d = %d, so <b>%s</b>." % (m, n, m - n, ans)
    elif k == 2:
        q = "Simplify (%s%s)%s." % (v, sup(m), sup(n))
        ans, w = v + sup(m * n), [v + sup(m + n), str(n) + v + sup(m), v + sup(m * n + 1)]
        e = "Power of a power: multiply the indices. %d × %d = %d, so <b>%s</b>." % (m, n, m * n, ans)
    elif k == 3:
        b = R.choice([2, 3, 4, 5, 10, -2, -3])
        p = R.randint(2, 5 if abs(b) < 5 else 3)
        val = b ** p
        q = "What is the value of %s%s?" % ("(%s)" % sn(b) if b < 0 else b, sup(p))
        ans = sn(val)
        w = [sn(b * p), sn(-val), sn(b ** (p - 1)), sn(abs(b) * p + 1)]
        e = "%s means %s, which is <b>%s</b>." % ("(%s)%s" % (sn(b), sup(p)) if b < 0 else "%d%s" % (b, sup(p)), " × ".join(["(%s)" % sn(b) if b < 0 else str(b)] * p), ans)
        return it4(q, ans, [x for x in w if x != ans], e)
    elif k == 4:
        c1, c2 = R.randint(2, 6), R.randint(2, 6)
        q = "Simplify %d%s%s × %d%s%s." % (c1, v, sup(m), c2, v, sup(n))
        ans = "%d%s%s" % (c1 * c2, v, sup(m + n))
        w = ["%d%s%s" % (c1 + c2, v, sup(m + n)), "%d%s%s" % (c1 * c2, v, sup(m * n)), "%d%s%s" % (c1 + c2, v, sup(m * n))]
        e = "Multiply the numbers (%d × %d = %d) and add the indices (%d + %d = %d): <b>%s</b>." % (c1, c2, c1 * c2, m, n, m + n, ans)
    else:
        n = R.randint(1, 4)
        b = R.choice([2, 3, 4, 5, 10])
        q = "What is the value of %d%s?" % (b, sup(-n))
        ans = frp(1, b ** n)
        w = [sn(-b ** n), sn(-b * n), frp(1, b * n) if b * n != b ** n else frp(1, b ** n + 1)]
        e = "A negative index means one over the power: %d%s = 1 ÷ %d%s = <b>%s</b>." % (b, sup(-n), b, sup(n), ans)
    return it4(q, ans, w, e)


def eq_expr(R, lv):
    v, u = R.sample(["x", "y", "a", "b", "m", "n"], 2)
    k = R.randrange(TIER(lv, 2, 3, 4, 4))
    if k == 0:
        a, b, c, d = R.randint(2, 9), R.randint(1, 9), R.randint(1, 9), R.randint(1, 9)
        q = "Simplify %d%s + %d%s + %d%s %s %d%s." % (a, v, b, u, c, v, M, d, u)
        ans = "%s%s %s %s" % ("" if a + c == 1 else a + c, v, "+" if b - d > 0 else M, ("%s%s" % ("" if abs(b - d) == 1 else abs(b - d), u))) if b != d else "%d%s" % (a + c, v)
        w = ["%d%s%s" % (a + b + c - d, v, u), "%d%s %s %d%s" % (a + c, v, "+", b + d, u), "%d%s %s %d%s" % (a - c if a != c else a + c + 1, v, "+", abs(b - d) + 1, u)]
        e = "Collect like terms: %d%s + %d%s = %d%s and %d%s − %d%s = %s%s. Answer: <b>%s</b>." % (a, v, c, v, a + c, v, b, u, d, u, sn(b - d), u, ans)
    elif k == 1:
        a, b = R.randint(2, 9), R.randint(1, 12) * R.choice([1, -1])
        q = "Expand %d(%s)." % (a, lin(1, b, v))
        ans = lin(a, a * b, v)
        w = [lin(a, b, v), lin(a, a + b, v), lin(a, -a * b, v)]
        e = "Multiply each term by %d: %d × %s and %d × %s. Answer: <b>%s</b>." % (a, a, v, a, sn(b), ans)
    elif k == 2:
        a, b, c = R.randint(2, 6), R.randint(1, 9), R.randint(2, 6)
        q = "Expand and simplify %d(%s + %d) + %d%s." % (a, v, b, c, v)
        ans = lin(a + c, a * b, v)
        w = [lin(a + c, b, v), lin(a * c, a * b, v), lin(a + c, a * b + c, v)]
        e = "%d(%s + %d) = %s. Add %d%s: <b>%s</b>." % (a, v, b, lin(a, a * b, v), c, v, ans)
    else:
        n = pick(R, NAMES)
        a, b = R.randint(2, 9), R.randint(1, 20)
        t = R.randrange(3)
        if t == 0:
            q = "%s thinks of a number %s, multiplies it by %d and then adds %d. Which expression shows the result?" % (n, v, a, b)
            ans, w = "%d%s + %d" % (a, v, b), ["%d(%s + %d)" % (a, v, b), "%s + %d + %d" % (v, a, b), "%d%s + %d" % (b, v, a)]
        elif t == 1:
            q = "%s thinks of a number %s, adds %d and then multiplies the answer by %d. Which expression shows the result?" % (n, v, b, a)
            ans, w = "%d(%s + %d)" % (a, v, b), ["%d%s + %d" % (a, v, b), "%s + %d × %d" % (v, b, a), "%d%s + %d" % (b, v, a)]
        else:
            q = "Pens cost %d dollars each and a pencil case costs %d dollars. Which expression gives the cost, in dollars, of %s pens and one pencil case?" % (a, b, v)
            ans, w = "%d%s + %d" % (a, v, b), ["%d(%s + %d)" % (a, v, b), "%d%s + %d" % (b, v, a), "%s + %d" % (v, a + b)]
        e = "Follow the order of the words. The answer is <b>%s</b>." % ans
    return it4(q, ans, w, e)


def eq_pattern(R, lv):
    a, b = R.randint(2, 9), R.randint(-5, 12)
    terms = [a * n + b for n in range(1, 5)]
    v = "n"
    k = R.randrange(2)
    if k == 0:
        q = "The pattern %s, … follows a rule. Which rule gives the n-th term?" % ", ".join(sn(t) for t in terms)
        ans = lin(a, b, v)
        w = [lin(1, a, v), lin(a, b + a, v), lin(b if b not in (0, a) else a + 1, a, v)]
        e = "The terms go up by %d each time, so the rule starts %d%s. %d × 1 = %d, and the first term is %s, so add %s: <b>%s</b>." % (a, a, v, a, a, sn(terms[0]), sn(b), ans)
        return it4(q, ans, [x for x in w if x != ans], e)
    n = R.randint(10, 60)
    q = "The rule for a pattern is %s. What is the %s term?" % (lin(a, b, "n"), "%d%s" % (n, "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")))
    val = a * n + b
    e = "Put n = %d: %d × %d %s %d = <b>%s</b>." % (n, a, n, "+" if b >= 0 else M, abs(b), sn(val))
    return it4(q, sn(val), [sn(a * n), sn(a + n + b), sn(val + a)], e)


def algebra_unit(G):
    sets = G.sets([(4, eq_solve), (3, eq_sub), (3, eq_index), (3, eq_expr), (2, eq_pattern)])
    body = lesson(
        "<p>An <b>equation</b> is balanced: do the same thing to both sides. Undo adding with subtracting and undo multiplying with dividing, "
        "in reverse order. To <b>substitute</b>, put each value in brackets and follow the order of operations.</p>"
        "<p>Index laws work when the base is the same: multiply → add the indices, divide → subtract the indices, power of a power → multiply them. "
        "Collect only like terms: 3x and 5x are like terms, 3x and 5y are not.</p>",
        [("Solve 4x + 7 = 31", ["Subtract 7: 4x = 24.", "Divide by 4."], "x = 6"),
         ("Simplify a⁵ × a³", ["Same base, so add the indices.", "5 + 3 = 8."], "a⁸")],
        ["Dividing before subtracting when solving 4x + 7 = 31.",
         "Multiplying the indices in a⁵ × a³ (it is a⁸, not a¹⁵).",
         "Forgetting that a negative number squared is positive: (−3)² = 9."])
    return dict(short="Equations, Indices and Expressions", title="NAPLAN Numeracy: Equations, Indices and Algebraic Expressions",
                meta="NAPLAN numeracy practice for Years 7 and 9: 1000 algebra questions on solving equations, substitution, index laws, expanding brackets and pattern rules, with worked answers.",
                kb="Do the same thing to both sides",
                ks="Undo operations in reverse order. Multiply powers: add the indices; divide: subtract them; power of a power: multiply them.",
                std="Solve linear equations; substitute values into expressions; apply the index laws with integer indices; expand and simplify algebraic expressions; find rules for linear patterns",
                body=body, sets=sets,
                faq=[("Which comes first when solving 3x + 5 = 20?", "Undo the + 5 first (subtract 5 to get 3x = 15), then undo the × 3 (divide by 3): x = 5."),
                     ("What is a⁰?", "Any non-zero number to the power 0 is 1, because a³ ÷ a³ = a⁰ and also equals 1."),
                     ("Are these questions in Year 7 and Year 9 NAPLAN?", "Yes. Equations, substitution and index laws appear in the Year 7 and Year 9 numeracy tests.")])


UNITS = [("chance", 13, chance, "Statistics and probability"),
         ("money-and-financial-maths", 14, money_unit, "Number"),
         ("time-and-timetables", 15, time_unit, "Measurement"),
         ("equations-indices-and-expressions", 16, algebra_unit, "Algebra")]
