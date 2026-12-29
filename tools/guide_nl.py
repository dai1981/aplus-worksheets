# -*- coding: utf-8 -*-
"""
Pictures of the Dutch classroom (used by guide.py). In nl/ write 4536, 12.000, 2,5, 12 : 3, 17 : 5 = 3 rest 2, 3 × 4, € 3,50, 25%, 8.15 uur, ‘ … ’
  !rek 7 5 | c                    rekenrek: 7 beads on the upper rod, 5 on the lower one (five red, five white);  !rek 8 = one rod
  !lijn 38 +20 +4 | c             lege getallenlijn: start and jumps (rijgen), the landing places are worked out
  !huis 10 1+9 _+7 | c            splitshuis;   !splits 8 + 5 > 2 3 | c = the number behind the sign split in two
  !kolom 348 + 275 / 523 - 187 | c      kolomsgewijs rekenen: hundreds, tens, ones each on a line (tekort with a minus sign)
  !cijfer 348 + 275 / 523 - 187 / 34 x 26 / 3,5 + 1,25 | c     cijferend rekenen with H T E on top (onthouden, inwisselen)
  !staart 864 6 | c               staartdeling: 6 / 864 \\ 144;   !hap 96 4 20 4 | c = in hapjes: 20 × and 4 × taken off
  !vtab kg 2 1 5 / € 6 3 15 / :2 x5 | c     verhoudingstabel with arrows between the columns (. = no arrow, ? = to find)
  !geld €10 €2 50c 20c | c        euro notes and coins;   !maand 3/2027 23 | c = page of the calendar, maandag first
  !lijnbus 8 +3 -5 | c                a bus with children, people get on and off at the stops
  !tulp r g r g ? | c             a row of tulips: r red, g yellow, p purple, w white, o orange, ? = empty
  !trap km hm dam m dm cm mm km>m | c     stairs of units;   !rij 0 20 7 | c = boxes from 0 to 20
  !strook 45 / 20 ? | c = whole and parts;  !verschil Sem:8 Noor:13 | c = two bars;  !bakjes star 3x4 | c = equal groups
  !turf Dier Turven Aantal / hond:5 kat:8 | c;  !beeld 2 apple=appel:4 star=…:3 | c = beelddiagram;  !stip 3 4 4 5 | c = dot plot
  !weeg kaas > cracker | c;  !kaart 6x5 school:B2 A1>C1>C3 | c = map with a route"""
import calendar, re
import guide_fr as F, guide_es as S, guide_it as I, guide_id as D, guide_tr as V, guide_ie as E, guide_au as A
from guide_ca import T
INK, R, B, G, O = F.INK, F.R, F.B, F.G, F.O
rc, ln = F.rc, F.ln


def rek(a, cap, fig):
    s = ""; n = len(a); s += rc(4, 8, 12, 44 * n + 8, "#c08a4e", INK, 2, 3) + rc(384, 8, 12, 44 * n + 8, "#c08a4e", INK, 2, 3)
    for r, t in enumerate(a):
        y = 34 + 44 * r; k = int(t); s += ln(16, y, 384, y, "#8a938f", 3)
        for i in range(10): s += "<circle cx='%g' cy='%g' r='14' fill='%s' stroke='%s' stroke-width='2'/>" % (32 + 29 * i if i < k else 368 - 29 * (9 - i), y, R if i < 5 else "#fff", INK)
    return fig(s, 400, 44 * n + 24, cap, cap)


def kolom(a, cap, fig):
    t = " ".join(a); op = "-" if " - " in t else "+"; P = [int(x) for x in t.split(" %s " % op)]; n = max(len(str(x)) for x in P); q = 30; s = ""
    X = lambda i: 46 + q * (n - 1 - i) + (q if op == "+" else 0) * 0; H = "ETHD"
    for i in range(n): s += rc(X(i) - 14, 2, 28, 24, ("#a9cdf0", "#b9dfb6", "#f7d488", "#f3b0a6")[i], "none", 0, 4) + T(X(i), 20, H[i], 15, INK)
    num = lambda v, y, c=INK: "".join(T(X(i), y, z, 23, c) for i, z in enumerate(str(v)[::-1]))
    y = 52
    for x in P: s += num(x, y); y += 30
    s += T(14, y - 30, "−" if op == "-" else "+", 24, INK) + ln(6, y - 20, X(0) + 18, y - 20); y += 8; tot = 0; x0 = X(0) + 34
    for i in range(n - 1, -1, -1):
        D = [x // 10 ** i % 10 * 10 ** i for x in P]; v = sum(D) if op == "+" else D[0] - D[1]; tot += v
        s += (num(abs(v), y, B) if v or 1 else "") + (T(X(len(str(abs(v))) - 1) - 20, y, "−", 22, R) if v < 0 else "") + T(x0, y - 1, (" %s " % ("+" if op == "+" else "−")).join(map(str, D)), 15, "#5c6a63").replace("text-anchor='middle'", "text-anchor='start'"); y += 29
    s += ln(6, y - 19, X(0) + 18, y - 19); s += num(tot, y + 7, O)
    if len(str(tot)) > n: s = s
    return fig("<g transform='translate(%d 0)'>%s</g>" % (22 if len(str(tot)) > n else 0, s), x0 + 9 * (n * 2 + 3) + 30, y + 18, cap, cap)


def cijfer(a, cap, fig):
    s = F.posee(a + (["cassage"] if " - " in " ".join(a) else []), cap, fig)
    return re.sub(r">([ucd])</text>", lambda m: ">%s</text>" % {"c": "H", "d": "T", "u": "E"}[m[1]], s)


def _tail(A0, b, steps, cap, fig, hap):
    q = 22; n = len(A0); x0 = 20 + 13 * len(str(b)); X = lambda i: x0 + 24 + q * i; s = T(12 + 6.5 * len(str(b)), 32, str(b), 23, INK) + ln(x0 + 12, 8, x0 + 2, 42) ; xr = X(n - 1) + 16; s += ln(xr, 8, xr + 10, 42)
    s += "".join(T(X(i), 32, z, 23) for i, z in enumerate(A0)); y = 32; Q = int(A0) // b
    s += T(xr + 22 + 6.5 * len(str(Q)), 32, str(Q), 23, O)
    for off, i, rest, note, nxt in steps:
        y += 28; w = max(len(off), len(rest) - (1 if nxt else 0)); s += "".join(T(X(i - len(off) + 1 + j), y, z, 21, B) for j, z in enumerate(off)) + (T(xr + 40, y, note, 17, G) if note else "")
        s += ln(X(i - w + 1) - 11, y + 7, X(i) + 11, y + 7, INK, 2) + T(X(i) + 20 if not hap else X(n - 1) + 20, y + 2, "−", 19, INK) ; y += 29
        e = i + (1 if nxt else 0); s += "".join(T(X(e - len(rest) + 1 + j), y, z, 22, G if e == n - 1 and not nxt and not hap else INK) for j, z in enumerate(rest))
    return fig(s, xr + (90 if hap else 34 + 13 * len(str(Q))), y + 14, cap, cap)


def staart(a, cap, fig):
    A0, b = a[0], int(a[1]); cur, st, L = 0, 0, []
    for i, z in enumerate(A0):
        cur = cur * 10 + int(z)
        if not st and cur < b: continue
        p = cur // b * b; cur -= p; st = 1; L.append((str(p), i, (str(cur) + A0[i + 1]).lstrip("0").rjust(1, "0") if i + 1 < len(A0) else str(cur), "", i + 1 < len(A0)))
    return _tail(A0, b, L, cap, fig, 0)


def hap(a, cap, fig):
    A0, b = a[0], int(a[1]); cur, L = int(A0), []
    for t in a[2:]: cur -= int(t) * b; L.append((str(int(t) * b), len(A0) - 1, str(cur), t + " ×", False))
    return _tail(A0, b, L, cap, fig, 1)


def vtab(a, cap, fig):
    P = " ".join(a).split(" / "); J = P[-1].split() if re.match(r"[:x.]", P[-1]) and len(P) > 2 else []; Q = [r.split() for r in (P[:-1] if J else P)]; n = len(Q[0]) - 1
    w0 = 12 + 9.2 * max(len(r[0]) for r in Q); w0 = max(60, w0); w = max(50, 14 + 10 * max(len(t) for r in Q for t in r[1:])); top = 40 if J else 6; s = ""
    for r, row in enumerate(Q):
        y = top + 36 * r; s += rc(4, y, w0, 36, "#dceee3" if r % 2 == 0 else "#fdeccb", INK, 2) + T(4 + w0 / 2, y + 24, row[0].replace("_", " "), 15.5, INK)
        for i, t in enumerate(row[1:]): s += rc(4 + w0 + i * w, y, w, 36, "#fff", INK, 2) + T(4 + w0 + (i + .5) * w, y + 25, t.replace("_", " "), 18, O if t == "?" else INK)
    for i, j in enumerate(J):
        if j == ".": continue
        x, X = 4 + w0 + (i + .5) * w + 6, 4 + w0 + (i + 1.5) * w - 6
        s += "<path d='M%g 36Q%g 12 %g 34' fill='none' stroke='%s' stroke-width='2.4'/><path d='M%g 38l-9 -5l7 -6Z' fill='%s'/>" % (x, (x + X) / 2, X, B, X + 1, B) + T((x + X) / 2, 17, j.replace("x", "× ").replace(":", ": "), 15, B)
    return fig(s, 8 + w0 + n * w, top + 36 * len(Q) + 5, cap, cap)


def geld(a, cap, fig): return re.sub(r">€(\d+)</text>", "> € \\1</text>", re.sub(r">(\d+)c</text>", r">\1 </text>", E.euro(a, cap, fig)))


MND = "januari februari maart april mei juni juli augustus september oktober november december".split()
def maand(a, cap, fig):
    m, y = map(int, a[0].split("/")); M = {int(t) for t in a[1:]}; w = 46; s = rc(4, 4, 7 * w, 28, O, INK, 1.6) + T(4 + 3.5 * w, 24, "%s %d" % (MND[m - 1], y), 16, "#fff")
    s += "".join(rc(4 + i * w, 32, w, 24, "#e6eef5", INK, 1.2) + T(4 + i * w + w / 2, 49, d, 13, INK) for i, d in enumerate("ma di wo do vr za zo".split())); W = calendar.Calendar(0).monthdayscalendar(y, m)
    for r, wk in enumerate(W):
        for i, d in enumerate(wk): s += rc(4 + i * w, 56 + r * 28, w, 28, "#ffd98a" if d in M else "#fff" if d else "#f1efe9", INK, 1.2) + (T(4 + i * w + w / 2, 76 + r * 28, str(d), 15, INK) if d else "")
    return fig(s, 8 + 7 * w, 60 + 28 * len(W), cap, cap)


def bus(a, cap, fig):
    v = int(a[0]); s = ""; x = 4; P = a[1:]
    def one(x, v): return rc(x, 26, 92, 44, "#f0c93d", INK, 2.4, 8) + "".join(rc(x + 8 + 20 * i, 32, 16, 14, "#dcecf8", INK, 1.4, 2) for i in range(4)) + "".join("<circle cx='%g' cy='72' r='9' fill='#444' stroke='%s' stroke-width='2'/>" % (x + d, INK) for d in (22, 70)) + T(x + 46, 65, str(v), 18, INK)
    s = one(x, v if a[0] != "?" else "?"); x += 98
    for t in P:
        k = int(t); v += k; s += ln(x, 50, x + 46, 50, INK, 2.4) + "<path d='M%g 50l-9 -5v10Z' fill='%s'/>" % (x + 50, INK) + rc(x + 8, 8, 32, 26, "#fff", G if k > 0 else R, 2.2, 5) + T(x + 24, 27, ("+" if k > 0 else "−") + str(abs(k)), 15, G if k > 0 else R); x += 54; s += one(x, v); x += 98
    return fig(s, x + 2, 88, cap, cap)


def tulp(a, cap, fig):
    C = {"r": R, "g": "#f0c022", "p": "#8a5cc0", "w": "#fff", "o": "#ea7a1f"}; s = ""; per = 10
    for i, t in enumerate(a):
        x, y = 22 + i % per * 38, 8 + i // per * 84
        if t == "?": s += rc(x - 15, y + 2, 30, 66, "#fff", O, 2.2, 5) + T(x, y + 44, "?", 24, O); continue
        s += ln(x, y + 28, x, y + 68, G, 3.4) + "<path d='M%g %gQ%g %g %g %gQ%g %g %g %gZ' fill='#8cc99a' stroke='%s' stroke-width='1.6'/>" % (x, y + 66, x + 15, y + 56, x + 14, y + 36, x + 3, y + 46, x, y + 66, INK) + "<path d='M%g %gL%g %gL%g %gL%g %gL%g %gL%g %gQ%g %g %g %gQ%g %g %g %gZ' fill='%s' stroke='%s' stroke-width='2'/>" % (x - 12, y + 2, x - 6, y + 10, x, y, x + 6, y + 10, x + 12, y + 2, x + 12, y + 18, x + 11, y + 31, x, y + 31, x - 11, y + 31, x - 12, y + 18, C[t], INK)
    return fig(s, min(len(a), per) * 38 + 8, 82 + (len(a) - 1) // per * 84, cap, cap)


def _eu(k):
    def f(a, cap, fig):
        import guide_eu
        return guide_eu.FIG[k](a, cap, fig)
    return f


FIG = {"rek": rek, "lijn": lambda a, c, f: A.empty(a, c, f).replace(">-", ">−"), "huis": _eu("haus"), "splits": _eu("zerlege"), "kolom": kolom, "cijfer": cijfer, "staart": staart, "hap": hap, "vtab": vtab, "geld": geld, "maand": maand, "lijnbus": bus, "tulp": tulp, "trap": S.escalera, "rij": S.tramos,
       "strook": F.barres, "verschil": S.compara, "bakjes": I.piatti, "turf": _eu("strich"), "beeld": D.gambar, "stip": V.nokta, "weeg": D.timbang, "kaart": D.peta}
WORD = {"Yes": "Ja", "No": "Nee", "AND": "EN", "OR": "OF", "NOT": "NIET", "hundreds": "H", "tens": "T", "ones": "E", "thousands": "D", "écart": "verschil", "¿?": "verschil", "selisih": "verschil", "diferença": "verschil", "diferencia": "verschil", "differenza": "verschil", "Differenz": "verschil",
        "triangular prism": "driezijdig prisma", "half of the circumference": "halve omtrek", "impossible": "onmogelijk", "unlikely": "kleine kans", "equal": "half om half", "even chance": "half om half", "likely": "grote kans", "certain": "zeker",
        "cube": "kubus", "cuboid": "balk", "sphere": "bol", "cylinder": "cilinder", "cone": "kegel", "pyramid": "piramide", "prism": "prisma", "Key": "Legenda", "Group": "Groep", "Tally": "Turven", "Frequency": "Aantal", "hour": "uur", "minute": "minuut"}
