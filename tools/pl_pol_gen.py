# -*- coding: utf-8 -*-
"""Język polski: funkcje pytań（maker(R, …) → item）。alfabet, głoski i sylaby, zdania z oznaczeniami [słowo|etykieta], luki, pisownia…"""
import re
from pl_sci import it
from ela_common import item_cs


def b(w):
    return "<b>%s</b>" % w


def pick4(R, ans, wrong):
    w = []
    for x in wrong:
        if x != ans and x not in w:
            w.append(x)
    if len(w) < 3:
        return None
    return R.sample(w, 3)


# ------------------------------------------------------------ alfabet, głoski, sylaby
ABC = "aąbcćdeęfghijklłmnńoóprsśtuwyzźż"
VOWEL = "aąeęioóuy"


def abc_key(w):
    return [ABC.index(c) if c in ABC else 99 for c in w.lower()]


def litera_po(R, before=False):
    i = R.randrange(1, len(ABC) - 1)
    a = ABC[i - 1] if before else ABC[i + 1]
    ws = pick4(R, a.upper(), [ABC[j].upper() for j in (i - 2, i + 2, i, (i + 3) % len(ABC), i - 3) if 0 <= j < len(ABC)])
    if not ws:
        return None
    s = "przed literą" if before else "po literze"
    return it("Jaka litera jest w alfabecie %s %s?" % (s, b(ABC[i].upper())), a.upper(), ws,
              "Fragment alfabetu: %s, %s, %s." % (ABC[i - 1].upper(), ABC[i].upper(), ABC[i + 1].upper()))


def abc_first(R, words, last=False):
    ws = R.sample(words, 4)
    if len({tuple(abc_key(w)[:1]) for w in ws}) < 4 and len({w[:2] for w in ws}) < 4:
        return None
    srt = sorted(ws, key=abc_key)
    a = srt[-1] if last else srt[0]
    q = "Który wyraz będzie %s w kolejności alfabetycznej?" % ("ostatni" if last else "pierwszy")
    return it(q, a, [w for w in ws if w != a], "Kolejność alfabetyczna: %s." % ", ".join(srt))


def abc_order(R, words):
    ws = R.sample(words, 3)
    srt = sorted(ws, key=abc_key)
    good = ", ".join(srt)
    bads = []
    for p in ((1, 0, 2), (0, 2, 1), (2, 1, 0), (1, 2, 0), (2, 0, 1)):
        x = ", ".join(srt[i] for i in p)
        if x != good:
            bads.append(x)
    return it("W którym wierszu wyrazy są ułożone w kolejności alfabetycznej?", good, R.sample(bads, 3), "Kolejność alfabetyczna: %s." % good)


def nsyl(w):
    """liczba sylab = liczba samogłosek, ale „i” przed samogłoską nie tworzy sylaby（nie, siano）"""
    w = w.lower()
    n = 0
    for i, c in enumerate(w):
        if c in VOWEL:
            if c == "i" and i + 1 < len(w) and w[i + 1] in VOWEL:
                continue
            n += 1
    return n


def sylaby(R, words):
    w = R.choice(words)
    n = nsyl(w)
    ws = pick4(R, str(n), [str(x) for x in (n - 1, n + 1, n + 2, n - 2) if x > 0])
    return it("Ile sylab ma wyraz %s?" % b(w), str(n), ws, "Wyraz „%s” ma %d %s." % (w, n, "sylabę" if n == 1 else "sylaby" if n < 5 else "sylab")) if ws else None


def podzial(R, rows):
    """rows: [(wyraz, „po-dział”)]"""
    w, good = R.choice(rows)
    n = good.count("-")
    import itertools
    bads = set()
    for k in (n, n + 1, max(1, n - 1)):
        for cut in itertools.combinations(range(1, len(w)), k):
            x = "-".join(w[i:j] for i, j in zip((0,) + cut, cut + (len(w),)))
            if x != good:
                bads.add(x)
    ws = pick4(R, good, sorted(bads))
    return it("Jak dzielimy wyraz %s na sylaby?" % b(w), good, ws, "Podział na sylaby: %s." % good) if ws else None


def samogloski(R, words):
    w = R.choice(words)
    n = sum(1 for c in w.lower() if c in VOWEL)
    ws = pick4(R, str(n), [str(x) for x in (n - 1, n + 1, n + 2, len(w) - n) if x > 0])
    v = [c for c in w.lower() if c in VOWEL]
    return it("Ile samogłosek jest w wyrazie %s?" % b(w), str(n), ws, "Samogłoski: %s." % ", ".join(v)) if ws else None


def glosek_pierwsza(R, words, kind):
    pool = [w for w in words if (w[0].lower() in VOWEL) == (kind == "v")]
    other = [w for w in words if (w[0].lower() in VOWEL) != (kind == "v")]
    a = R.choice(pool)
    s = "samogłoskę" if kind == "v" else "spółgłoskę"
    return it("Który wyraz zaczyna się na %s?" % s, a, R.sample(other, 3), "„%s” zaczyna się na %s „%s”." % (a, s, a[0]))


# ------------------------------------------------------------ zdania z oznaczeniami
MARK = re.compile(r"\[([^\]|]+)\|([a-ząćęłńóśźż]+)\]")


def strip(s):
    return MARK.sub(lambda m: m.group(1), s)


def chunks(s):
    return [(m.group(1), m.group(2)) for m in MARK.finditer(s)]


def mark_find(R, rows, ask, stem="Wskaż %s w zdaniu:<br>%s"):
    s = R.choice(rows)
    ch = chunks(s)
    labs = [l for _, l in ch if l in ask]
    if not labs:
        return None
    lab = R.choice(labs)
    anss = [t for t, l in ch if l == lab]
    if len(anss) > 1:
        return None
    ans = anss[0]
    other = [t for t, l in ch if l != lab]
    words = [w.strip(",.?!—–") for w in strip(s).split()]
    same = set(ans.split())
    words = [w for w in words if w not in same and len(w) > 1]
    ws = pick4(R, ans, other + [w for w in words if w not in other])
    if not ws:
        return None
    return it(stem % (ask[lab], strip(s)), ans, ws, "„%s” – %s." % (ans, ask[lab]))


def mark_name(R, rows, labels, stem="Czym jest podkreślony fragment zdania?<br>%s", extra=()):
    s = R.choice(rows)
    ch = [(t, l) for t, l in chunks(s) if l in labels]
    if not ch:
        return None
    t, l = R.choice(ch)
    done = [False]

    def sub(m):
        if not done[0] and m.group(1) == t and m.group(2) == l:
            done[0] = True
            return "<u>%s</u>" % m.group(1)
        return m.group(1)
    q = MARK.sub(sub, s)
    ws = pick4(R, labels[l], [labels[x] for x in labels if labels[x] != labels[l]] + [x for x in extra if x != labels[l]])
    if not ws:
        return None
    return it(stem % q, labels[l], ws, "„%s” – %s." % (t, labels[l]))


# ------------------------------------------------------------ ogólne
def gap(R, rows):
    """rows: [(zdanie z ___, odpowiedź, [błędne], wyjaśnienie)]"""
    q, a, bad, e = R.choice(rows)
    ws = pick4(R, a, bad)
    return it(q, a, ws, e) if ws else None


def gapcs(R, rows):
    q, a, bad, e = R.choice(rows)
    ws = pick4(R, a, bad)
    return item_cs(q, a, ws, e) if ws else None


def spell(R, rows, stem="Który wyraz jest napisany poprawnie?"):
    """rows: [(dobrze, [źle…], zasada)]"""
    good, bad, why = R.choice(rows)
    ws = pick4(R, good, bad)
    return it(stem, good, ws, "Poprawnie: %s – %s" % (good, why)) if ws else None


def fill(R, rows):
    """rows: [(wyraz z _, litera, [inne], zasada)]：„Jaką literę wpiszesz: g_ra?”"""
    w, a, bad, why = R.choice(rows)
    ws = pick4(R, a, bad)
    return it("Co należy wpisać w miejsce kreski: %s?" % b(w), a, ws, "%s – %s" % (w.replace("_", a), why)) if ws else None


def sent_right(R, rows, stem="Które zdanie jest zapisane poprawnie?"):
    """rows: [(dobre zdanie, [złe zdania], wyjaśnienie)]"""
    i = R.randrange(len(rows))
    good, bad, e = rows[i]
    others = [x for j, (_, bb, _) in enumerate(rows) if j != i for x in bb]
    if len(others) < 3:
        return None
    return item_cs(stem, good, R.sample(others, 3), e)


def sent_wrong(R, rows, stem="W którym zdaniu jest błąd?"):
    i = R.randrange(len(rows))
    good, bad, e = rows[i]
    a = R.choice(bad)
    others = [g for j, (g, _, _) in enumerate(rows) if j != i]
    return item_cs(stem, a, R.sample(others, 3), "Poprawnie: „%s” %s" % (good, e))


def form(R, rows, labels, stem):
    """rows: [(podstawa, {etykieta: forma})]。„Podaj X wyrazu Y”"""
    base, fs = R.choice(rows)
    lab = R.choice([l for l in labels if l in fs])
    a = fs[lab]
    others = [v for l, v in fs.items() if v != a] + [v for bb, ff in rows if bb != base for l, v in ff.items() if l == lab]
    ws = pick4(R, a, [x for x in others if x != a][:4] + R.sample(others, min(len(others), 4)))
    if not ws:
        return None
    return it(stem % (labels[lab], b(base)), a, ws, "%s: %s – %s." % (labels[lab][:1].upper() + labels[lab][1:], base, a))


def wcount(R, rows):
    s = R.choice(rows)
    n = len(s.rstrip(".?!").split())
    ws = pick4(R, str(n), [str(x) for x in (n - 1, n + 1, n + 2, n - 2) if x > 0])
    return it("Ile wyrazów jest w zdaniu?<br>%s" % s, str(n), ws, "Zdanie ma %d wyrazów: %s" % (n, " / ".join(s.rstrip(".?!").split()))) if ws else None


def word_order(R, rows):
    s = R.choice(rows)
    w = s.rstrip(".?!").split()
    end = s[-1]
    first = w[0]
    bads = set()
    for _ in range(40):
        x = w[:]
        R.shuffle(x)
        t = " ".join(x)
        if t != " ".join(w):
            t = t[0].upper() + t[1:].lower() if False else t
            bads.add(t[0].upper() + t[1:] + end)
    bads = [x for x in sorted(bads) if x.split()[0] != first or x != s]
    ws = pick4(R, s, bads)
    if not ws:
        return None
    return item_cs("Które zdanie ma właściwą kolejność wyrazów?", s, ws, "Poprawnie: %s" % s)


SWAPS = [("rz", "ż"), ("ż", "rz"), ("ż", "sz"), ("rz", "sz"), ("ch", "h"), ("h", "ch"), ("ó", "u"), ("u", "ó"), ("ę", "en"), ("ą", "on"),
         ("ę", "em"), ("ą", "om"), ("dz", "c"), ("w", "f"), ("b", "p"), ("d", "t"), ("g", "k"), ("z", "s")]


def variants(w, swaps=SWAPS):
    out = set()
    for a, b_ in swaps:
        i = w.find(a)
        while i >= 0:
            if not (a == "h" and w[max(0, i - 1):i + 1] == "ch") and not (a == "z" and w[i:i + 2] in ("zz",)) and not (a == "u" and w[max(0, i - 1):i + 1] == "ó"):
                if not (a in ("z", "ż") and w[max(0, i - 1):i + 1] in ("rz", "dz", "rż")) and not (a == "z" and w[i - 1:i + 1] in ("rz", "dz")):
                    out.add(w[:i] + b_ + w[i + len(a):])
            i = w.find(a, i + 1)
    out.discard(w)
    return sorted(out)


def spell2(R, rows, stem="Który wyraz jest napisany poprawnie?", swaps=SWAPS):
    """rows: [(dobrze, zasada)]。błędne formy tworzymy zamianą liter"""
    good, why = R.choice(rows)
    bad = variants(good, swaps)
    if len(bad) < 3:
        return None
    return it(stem, good, R.sample(bad, 3), "Poprawnie: %s – %s." % (good, why))
