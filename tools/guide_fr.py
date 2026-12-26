# -*- coding: utf-8 -*-
"""
Pictures of the French classroom (used by guide.py):
  !posee 38 + 25 | c              written addition: columns d u, the carry in a red circle above;  !posee 12,5 + 3,75 also works; three numbers too
  !posee 52 - 27 cassage | c      subtraction, one ten is broken (4 and 12 above);  !posee 52 - 27 compensation = the 10 and the 1 added
  !posee 34 x 6 / 34 x 26 | c     multiplication with the partial products
  !potence 87 5 | c               division « en potence », with the subtractions;  !potence 87 5 2 = two decimals of the quotient
  !barres 34:élèves / 20:filles ?:garçons | c     schéma en barres parties-tout: the whole above, the parts below (lengths in proportion, ? is worked out)
  !compar Léa:8 Tom:11 | c        schéma de comparaison: two or three bars, the difference marked by an arrow;  Louise:21x5 = five parts of 21
  !file 12 20 15 | c              file numérique: boxes from 12 to 20, 15 is hidden; more numbers = more hidden boxes; =17 = coloured
  !graine 47 | c                  47 as sticks: 4 bundles of ten and 7 single ones
  !doseur 1000 200 5 440 mL | c   measuring jug: highest mark, step written, spaces in a step, level, unit
  !cent 100 37 | c           squares cut in 100 (columns of ten, then small squares)
  !cases 5 4 star:B3 tree:D1 A1>C2 | c   quadrillage, letters below, 1 is the bottom line; icons in cells; A1>C1>C2 = a path
  !tableau centaines dizaines unités / 2 4 7 / 0 3 5 | c   numeration table with coloured heads (first letters c d u ... give the colour)"""
import re
from guide_ca import T
INK, R, B, G, O = "#2b2b2b", "#d0402f", "#2f6fb4", "#2f8f57", "#c9791a"
NB = "\u00a0"
HC = {"u": ("#dcebf8", B), "d": ("#fde0da", R), "c": ("#dff0e3", G)}
def rc(x, y, w, h, f, s=INK, sw=2, rx=0): return "<rect x='%g' y='%g' width='%g' height='%g' rx='%g' fill='%s' stroke='%s' stroke-width='%g'/>" % (x, y, w, h, rx, f, s, sw)
def ln(x, y, X, Y, c=INK, w=2.5): return "<path d='M%g %gL%g %g' stroke='%s' stroke-width='%g' fill='none' stroke-linecap='round'/>" % (x, y, X, Y, c, w)
def heads(n): return ["u", "d", "c", "u", "d", "c", "u", "d", "c"][:n]


def posee(a, cap, fig):
    t = " ".join(a); mode = "c" if t.endswith("compensation") else "k"; t = re.sub(r" (cassage|compensation)$", "", t)
    op = "x" if " x " in t else "-" if " - " in t else "+"; P = t.split(" %s " % op); q, s = 34, ""
    if op == "x":
        A, M = P; dp = lambda x: len(x.partition(",")[2]); dA, dM = dp(A), dp(M); A, M = A.replace(",", ""), M.replace(",", ""); k, m = int(A), int(M); parts = [k * int(z) * 10 ** i for i, z in enumerate(M[::-1])] if len(M) > 1 else []; rows = [str(x) for x in parts] + [str(k * m).zfill(dA + dM + 1)]
        n = max(len(x) for x in rows + [A, M]) + 1; W = n * q + 16; X = lambda i: W - 14 - q * i - q / 2      # i = place from the right
        def put(txt, y, col=INK, dim=0):
            for i, z in enumerate(txt[::-1]): out.append(T(X(i), y, z, 25, "#a9a197" if dim and i < dim else col))
        out = []; comma = lambda d, y, col=INK: out.append(T(X(d) + q / 2, y + 2, ",", 27, col)) if d else None
        put(A, 34); put(M, 66); out.append(T(X(n - 1), 66, "×", 24)); out.append(ln(8, 78, W - 8, 78)); y = 108
        for i, r in enumerate(rows[:-1]):
            put(r, y, B if i % 2 == 0 else G, i); y += 32
            if i: out.append(T(X(n - 1), y - 32, "+", 22))
        if parts: out.append(ln(8, y - 22, W - 8, y - 22)); y += 6
        put(rows[-1], y, O); comma(dA, 34); comma(dM, 66); comma(dA + dM, y, O); return fig("".join(out), W, y + 14, cap, cap)
    D = max(len(x.partition(",")[2]) for x in P); I = max(len(x.partition(",")[0]) for x in P)
    V = [int(x.replace(",", "") + "0" * (D - len(x.partition(",")[2]))) for x in P]; tot = sum(V) if op == "+" else V[0] - V[1]
    n = max(I + D, len(str(tot))); g = 14 if D else 0; W = (n + 1) * q + g + 16
    X = lambda i: W - 10 - q / 2 - q * i - (g if i >= D else 0)
    z = [[v // 10 ** i % 10 for i in range(n)] for v in V]; ty = 74
    if not D and n < 4:
        for i, h in enumerate(heads(n)): s += rc(X(i) - q / 2 + 1, 4, q - 2, 24 + 32 * (len(P) + 1) + 52, HC[h][0], "none", 0, 6) + T(X(i), 23, h, 15, HC[h][1])
    for r, x in enumerate(P):
        L = len(x.replace(",", "")) - len(x.partition(",")[2])
        for i in range(n):
            if i >= D + L or i < D - len(x.partition(",")[2]) - 0: 
                if i < D: s += T(X(i), ty + 32 * r + 12, "0", 25, "#b9b0a2")
                continue
            s += T(X(i), ty + 32 * r + 12, str(z[r][i]), 25)
        if D: s += T(X(D - 1) - q / 2 - 7, ty + 32 * r + 12, ",", 25)
    yb = ty + 32 * (len(P) - 1) + 24; s += ln(6, yb, W - 6, yb) + T(16, ty + 32 * (len(P) - 1) + 12, "−" if op == "-" else "+", 25)
    if op == "+":
        c = 0
        for i in range(n):
            if c: s += "<circle cx='%g' cy='46' r='11' fill='#fff' stroke='%s' stroke-width='2'/>" % (X(i), R) + T(X(i), 52, str(c), 16, R)
            c = (sum(r[i] for r in z) + c) // 10
    elif mode == "k":
        cur = z[0][:]
        for i in range(n):
            if cur[i] < z[1][i]:
                j = i + 1
                while cur[j] == 0: j += 1
                for m in range(j, i, -1): cur[m] -= 1; cur[m - 1] += 10
        for i in range(n):
            if cur[i] != z[0][i]: s += ln(X(i) - 10, ty + 14, X(i) + 10, ty - 8, R, 2.6) + T(X(i), 51, str(cur[i]), 18, R)
    else:
        b = 0
        for i in range(n):
            nb = 1 if z[0][i] < z[1][i] + b else 0
            if nb: s += T(X(i) - 15, ty + 2, "1", 15, R)
            if b: s += T(X(i) + (-17 if D and i >= D else 16), ty + 50, "+1", 12, R)
            b = nb
    L = max(len(str(tot)), D + 1)
    for i in range(L): s += T(X(i), yb + 28, str(tot // 10 ** i % 10), 25, O)
    if D: s += T(X(D - 1) - q / 2 - 7, yb + 28, ",", 25, O)
    return fig(s, W, yb + 40, cap, cap)


def potence(a, cap, fig):
    A, b, d = a[0], int(a[1]), int(a[2]) if len(a) > 2 else 0; q, s = 24, ""; N = len(A) + d; dig = A + "0" * d; W0 = N * q + 34
    X = lambda i: 36 + q * i + (10 if d and i >= len(A) else 0); cur, Q, y, st = 0, "", 34, 0
    s += "".join(T(X(i), y, z, 24) for i, z in enumerate(A)) + (T(X(len(A)) - 17, y, ",", 24) if d else "")
    for i, z in enumerate(dig):
        cur = cur * 10 + int(z)
        if i >= len(A): s += T(X(i), y - (0 if i > len(A) - 1 and st else 0), "0", 24, "#a9a197")
        if not st and cur < b and i < len(A) - 1: continue
        k = cur // b; Q += str(k)
        if i == len(A) - 1 and d: Q += ","
        p = str(k * b)
        if k or not st:
            if i >= 0 and st == 0 and len(str(cur)) >= 1: pass
            y += 28; s += "".join(T(X(i - len(p) + 1 + j), y, u, 22, B) for j, u in enumerate(p)) + T(X(i - max(len(p), len(str(cur)))), y, "−", 22, B) + ln(X(i - max(len(p), len(str(cur))) + 1) - 11, y + 7, X(i) + 11, y + 7, INK, 2)
            cur -= k * b; y += 30; t = str(cur); s += "".join(T(X(i - len(t) + 1 + j), y, u, 24, G if i == N - 1 else INK) for j, u in enumerate(t))
        if i < N - 1 and i + 1 < len(A): s += T(X(i + 1), y, dig[i + 1], 24)
        st = 1
    x0 = X(N - 1) + 24; w = max(len(Q), len(str(b))) * 16 + 30
    s += ln(x0, 10, x0, max(y + 6, 78)) + ln(x0, 44, x0 + w, 44) + T(x0 + w / 2, 34, str(b), 24) + T(x0 + w / 2, 74, Q.replace(",", ","), 24, O)
    return fig(s, x0 + w + 6, max(y, 78) + 12, cap, cap)


def _p(t): v, _, n = t.partition(":"); return v, n.replace("_", " ")
def barres(a, cap, fig):
    up, dn = " ".join(a).split(" / "); W, L = _p(up); P = [_p(x) for x in dn.split()]; f = lambda v: float(v.replace(",", "."))
    k = [f(v) if v != "?" else None for v, _ in P]; tot = f(W) if W != "?" else sum(k); un = k.count(None)
    k = [v if v is not None else (tot - sum(x for x in k if x is not None)) / un for v in k]; w = 340.0; mn = min(62.0, w / len(P))
    ws = [max(mn, w * v / tot) for v in k]; z = w / sum(ws); ws = [v * z for v in ws]; x = 6; col = ["#fde3c8", "#d7e8f8", "#dff0e3", "#efe0f6", "#fbe9a9", "#f7d4cc"]
    s = rc(6, 6, w, 46, "#fff8e8" if W != "?" else "#fff", INK, 2.2, 5) + T(6 + w / 2, 35, W + (" " + L if L else ""), 19, O if W == "?" else INK)
    for i, ((v, n), wi) in enumerate(zip(P, ws)):
        s += rc(x, 56, wi, 46, "#fff" if v == "?" else col[i % 6], INK, 2.2, 5) + T(x + wi / 2, 85 if not n else 77, v, 19, O if v == "?" else INK) + (T(x + wi / 2, 95, n, 13) if n else ""); x += wi
    return fig(s, 352, 108, cap, cap)


def compar(a, cap, fig):
    P = [t.rsplit(":", 1) for t in a]; f = lambda v: float(v.replace(",", ".").split("x")[0]) * int((v.split("x") + ["1"])[1]); k = [f(v) for _, v in P]; m = max(k); w = 230.0 / m; s = ""; col = ["#fde3c8", "#d7e8f8", "#dff0e3"]
    for i, ((n, v), x) in enumerate(zip(P, k)): s += T(98, 34 + 44 * i, n.replace("_", " "), 16, INK, True, "end") + (rc(106, 10 + 44 * i, max(26, x * w), 36, col[i % 3], INK, 2.2, 5) + T(106 + max(26, x * w) / 2, 35 + 44 * i, v, 18) if "x" not in v else "".join(rc(106 + j * x * w / int(v.split("x")[1]), 10 + 44 * i, x * w / int(v.split("x")[1]), 36, col[i % 3], INK, 2.2, 5) + T(106 + (j + .5) * x * w / int(v.split("x")[1]), 35 + 44 * i, v.split("x")[0], 17) for j in range(int(v.split("x")[1]))))
    if len(k) == 2 and not any("x" in v for _, v in P):
        j = 0 if k[0] < k[1] else 1; X = 106 + max(26, k[j] * w); y = 28 + 44 * j
        s += "<path d='M%g %gH336' stroke='%s' stroke-width='2.4' stroke-dasharray='6 5' fill='none'/>" % (X + 3, y, R) + (T((X + 338) / 2, y + (-8 if j else 22 - 28 * 1), "écart", 14, R) if 336 - X > 46 else "")
    return fig(s, 344, 12 + 44 * len(k), cap, cap)


def file(a, cap, fig):
    lo, hi = int(a[0]), int(a[1]); H = {int(x) for x in a[2:] if x[0] != "="}; C = {int(x[1:]) for x in a[2:] if x[0] == "="}; s = ""; w = 38 if hi < 100 else 46; per = 10
    for i, v in enumerate(range(lo, hi + 1)):
        x, y = 4 + i % per * w, 4 + i // per * 44; s += rc(x, y, w, 36, "#fff" if v in H else "#ffd98a" if v in C else "#eaf3ec", INK, 1.8) + T(x + w / 2, y + 25, "?" if v in H else str(v), 17, O if v in H else INK)
    n = hi - lo + 1; return fig(s, 8 + min(n, per) * w, 4 + (n + per - 1) // per * 44, cap, cap)


def graine(a, cap, fig):
    n = int(a[0]); s = ""; x = 6
    for i in range(n // 10):
        s += "".join(ln(x + 4 + j * 4, 8, x + 4 + j * 4, 74, "#b7793a" if j % 2 else "#d59a55", 3.4) for j in range(10)) + rc(x, 34, 44, 11, R, INK, 1.2, 3) + T(x + 22, 94, "10", 15, R); x += 56
    for i in range(n % 10): s += ln(x + 6 + i * 13, 8, x + 6 + i * 13, 74, "#b7793a", 4)
    if n % 10: s += T(x + 6 + (n % 10 - 1) * 6.5, 94, str(n % 10), 15, B); x += n % 10 * 13
    return fig(s, x + 6, 102, cap, cap)


def tableau(a, cap, fig):
    P = [p.split() for p in " ".join(a).split(" / ")]; n = len(P[0]); w = max(58, max(len(h) for h in P[0]) * 8.5 + 14); s = ""
    for i, h in enumerate(P[0]):
        f, c = HC.get(h[0].lower(), ("#eceff2", INK)); s += rc(4 + i * w, 4, w, 32, f, INK, 2) + T(4 + i * w + w / 2, 25, h, 15 if w > 58 else 17, c if h[0] in "udc" else INK)
        for r, row in enumerate(P[1:]): s += rc(4 + i * w, 36 + 38 * r, w, 38, "#fff", INK, 2) + T(4 + i * w + w / 2, 62 + 38 * r, "" if row[i] == "." else row[i], 22)
    return fig(s, 8 + n * w, 40 + 38 * (len(P) - 1), cap, cap)


def cases(a, cap, fig):
    import guide_sci
    n, m, q = int(a[0]), int(a[1]), 44; s = ""; C = lambda k: (30 + q * (ord(k[0]) - 65) + q / 2, 6 + q * (m - int(k[1:])) + q / 2)
    for i in range(n):
        for j in range(m): s += rc(30 + q * i, 6 + q * j, q, q, "#fff" if (i + j) % 2 else "#f3f8f4", "#9db3a5", 1.4)
        s += T(30 + q * i + q / 2, 6 + q * m + 20, chr(65 + i), 16, G)
    for j in range(m): s += T(16, 6 + q * j + q / 2 + 6, str(m - j), 16, G)
    for t in a[2:]:
        if ">" in t:
            P = [C(k) for k in t.split(">")]; s += "<circle cx='%g' cy='%g' r='9' fill='%s'/>" % (P[0] + (R,))
            for (x, y), (X, Y) in zip(P, P[1:]): s += ln(x, y, X, Y, R, 3.5)
            (x, y), (X, Y) = P[-2:]; dx, dy = (X > x) - (X < x), (Y > y) - (Y < y)
            s += "<path d='M%g %gL%g %gL%g %gZ' fill='%s'/>" % (X + 9 * dx, Y + 9 * dy, X - 5 * dx + 8 * dy, Y - 5 * dy + 8 * dx, X - 5 * dx - 8 * dy, Y - 5 * dy - 8 * dx, R)
        else: k, c = t.split(":"); x, y = C(c); s += guide_sci.icon(k, x, y, .42)
    return fig(s, 36 + q * n, 32 + q * m, cap, cap)


def cent(a, cap, fig):
    s, x0 = "", 6
    for t in a:                                    # 37 of 100 small squares, by columns of ten;  100 = a whole
        k, q = int(t), 15
        for i in range(100): s += rc(x0 + q * (i // 10), 6 + q * (9 - i % 10), q, q, "#8fcaa6" if i < k // 10 * 10 else "#f4c98a" if i < k else "#fff", "#7f9a8a", 1)
        s += "<rect x='%g' y='6' width='150' height='150' fill='none' stroke='%s' stroke-width='2.4'/>" % (x0, INK); x0 += 172
    return fig(s, x0 - 14, 162, cap, cap)


def doseur(a, cap, fig):
    hi, st, n, v = float(a[0]), float(a[1]), int(a[2]), float(a[3]); H = 170; Y = lambda u: 186 - H * u / hi * .94; s = ""      # doseur 1000 200 5 440 mL
    s += "<path d='M42 %gH158V186H42Z' fill='#9fd0ee'/>" % Y(v) + "<path d='M42 12V186H158V12M158 52h18q12 0 12 12v44q0 12 -12 12h-18' fill='none' stroke='%s' stroke-width='3.4' stroke-linecap='round'/>" % INK
    for i in range(1, int(round(hi / st)) * n + 1):
        u = i * st / n; b = i % n == 0; s += ln(42, Y(u), 42 + (30 if b else 16), Y(u), INK, 2.4 if b else 1.5) + (T(98, Y(u) + 5, "{:,g}".format(u).replace(",", "\u00a0").replace(".", ","), 15) if b else "")
    return fig(s + ln(150, Y(v), 206, Y(v), R, 2.4) + T(100, 206, a[4], 15, G), 220, 212, cap, cap)


FIG = {"doseur": doseur, "cent": cent, "cases": cases, "posee": posee, "potence": potence, "barres": barres, "compar": compar, "file": file, "graine": graine, "tableau": tableau}
WORD = {"Yes": "Oui", "No": "Non", "AND": "ET", "OR": "OU", "NOT": "NON", "hundreds": "centaines", "tens": "dizaines", "ones": "unités", "thousands": "milliers", "triangular prism": "prisme droit", "half of the circumference": "demi-périmètre",
        "impossible": "impossible", "unlikely": "peu probable", "equal": "une chance sur deux", "likely": "probable", "certain": "certain", "cube": "cube", "cuboid": "pavé droit", "sphere": "boule", "cylinder": "cylindre", "cone": "cône", "pyramid": "pyramide", "prism": "prisme"}


def space(h):
    """French spacing in the finished page: a no-break space before : ; ? ! % € and inside « »"""
    def f(m):
        t = m.group(0); t = re.sub(r" (?=[:;?!%€»])", NB, t); t = t.replace("« ", "«" + NB)
        t = re.sub(r"(?<=\d) h(?: (?=\d\d(?!\d)))?", lambda k: NB + "h" + (NB if k.group(0).endswith(" ") else ""), t)
        return re.sub(r"(?<=\d) (?=(?:L|cL|dL|mL|hL|kWh|GHz|kHz|MHz|mol|°)(?![\w/]))", NB, t)
    return re.sub(r"(?<=>)[^<]+", f, h)
