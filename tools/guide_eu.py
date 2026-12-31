# -*- coding: utf-8 -*-
"""
Guides in German, French, Spanish and Portuguese (used by guide.py): the way of writing numbers, and pictures of the classrooms.
In the text write 0,5 and 12 345 (a normal space; the page gets a no-break space), in de/ 3 · 4 and 12 : 3, 17 : 5 = 3 Rest 2, 3,50 €, 8:15 Uhr.
In the figure lines (!line, !plot ...) before the | write 0.5; the page shows 0,5.
  !zwanzig 8+5 -3 | c            Zwanzigerfeld: 8 red and 5 blue counters; -3 = the last three are taken away; !zwanzig 7 = only 7
  !tafel 100 23 24 33 | c        Hundertertafel with marked numbers;  !tafel 40 5 10 15 = only the rows up to 40;  a-b = a run
  !mauer 3 4 2 | c               Zahlenmauer, bottom row; the rows above are worked out. _ in a second part hides: !mauer 3 4 2 / 1.2 2.1 (row.place from below, from 1)
  !haus 10 1+9 2+8 _+7 | c       Zahlenhaus
  !karo 632 ~ 257 (Entbündeln) / !karo 348 + 275 | c            written calculation on squared paper with carries: a + b (+ c), a - b, a x b, a : b
  !zerlege 8 + 5 > 2 3 | c       the number after the sign is split: 8 + 5 with branches 2 and 3
  !stellen H Z E / 3 4 5 / 0 7 2 | c    place-value table, any headings
  !reihe apple 5 / banana 5-2 / ball 3+4 | c   rows of things (names of sci_kids and k_pics); - = crossed out, + = a gap
  !feld 65 | c                             Hunderterfeld: 65 of 100 dots coloured, row by row
  !rects 6x4 8x3 5x3+3x2 | c              rectangles of unit squares with the lengths; a+b = an L: b (the same corner) under a
  !strich Tier Striche Anzahl / Hund:5 Katze:8 | c   tally table, first the three headings
  !streifen Blau:5:b Rot:3:r / ... = guide.py !strip;   money: !euro 1c 50c €2 €10 (guide_ie.py)"""
import re
from guide_ca import T
INK, G, O, R, B, GR = "#2b2b2b", "#006633", "#d98a1f", "#d9483b", "#2f7fc4", "#8a938f"
EU = ("de/", "at/", "ch/", "fr/", "es/", "br/", "it/", "ar/", "id/", "vn/", "tr/", "nl/", "pl/", "se/", "no/", "dk/")
_G = re.compile(r"(?<![\d,.])\d{1,3}(?: \d{3})+(?![\d])")


def rc(x, y, w, h, f, s=INK, sw=2, rx=0): return "<rect x='%g' y='%g' width='%g' height='%g' rx='%g' fill='%s' stroke='%s' stroke-width='%g'/>" % (x, y, w, h, rx, f, s, sw)
def ln(x, y, X, Y, c=INK, w=2.5): return "<path d='M%g %gL%g %g' stroke='%s' stroke-width='%g' fill='none' stroke-linecap='round'/>" % (x, y, X, Y, c, w)


def zwanzig(a, cap, fig):
    m = re.match(r"(\d+)(?:\+(\d+))?$", a[0]); p, q = int(m[1]), int(m[2] or 0); k = -int(a[1]) if len(a) > 1 else 0; n = p + q; s = ""
    for i in range(20):
        x, y = 24 + i % 10 * 34 + (14 if i % 10 > 4 else 0), 24 + i // 10 * 36
        c = R if i < p else B
        s += "<circle cx='%d' cy='%d' r='14' fill='%s' stroke='%s' stroke-width='2'/>" % (x, y, c if i < n else "#fff", INK if i < n else "#c9c2b6")
        if n - k <= i < n: s += ln(x - 13, y + 13, x + 13, y - 13, INK, 3.5)
    return fig(s, 368, 84, cap, cap)


def tafel(a, cap, fig):
    M = int(a[0]); K = set(); s = ""
    for t in a[1:]:
        u = t.split("-"); K |= set(range(int(u[0]), int(u[-1]) + 1))
    for v in range(1, M + 1):
        x, y = 4 + (v - 1) % 10 * 34, 4 + (v - 1) // 10 * 30
        s += rc(x, y, 34, 30, "#ffd98a" if v in K else "#fff", "#b9b0a2", 1.4) + T(x + 17, y + 21, str(v), 16, INK)
    return fig(s, 348, 8 + (M + 9) // 10 * 30, cap, cap)


def mauer(a, cap, fig):
    P = " ".join(a).split(" / "); L = [[int(x) for x in P[0].split()]]; H = set(P[1].split()) if len(P) > 1 else set()
    while len(L[-1]) > 1: L.append([x + y for x, y in zip(L[-1], L[-1][1:])])
    n = len(L[0]); s = ""
    for r, row in enumerate(L):
        for i, v in enumerate(row):
            x, y = 4 + i * 78 + r * 39, 4 + (n - 1 - r) * 42; h = "%d.%d" % (r + 1, i + 1) in H
            s += rc(x, y, 74, 38, "#fff" if h else "#fbe3c0" if r else "#dceee3", INK, 2, 4) + T(x + 37, y + 26, "?" if h else str(v), 20, O if h else INK)
    return fig(s, 4 + n * 78, 4 + n * 42, cap, cap)


def haus(a, cap, fig):
    P = [x.split("+") for x in a[1:]]; h = 58 + 34 * len(P)
    s = "<path d='M6 56L90 8L174 56Z' fill='#e9a08f' stroke='%s' stroke-width='2.5'/>" % INK + T(90, 48, a[0], 24, INK)
    for i, (x, y) in enumerate(P):
        Y = 56 + 34 * i
        for j, v in enumerate((x, y)): s += rc(16 + 74 * j, Y, 74, 34, "#fff" if v == "_" else ("#fdeccb", "#dcebf8")[j], INK, 2) + T(53 + 74 * j, Y + 24, "?" if v == "_" else v, 20, O if v == "_" else INK)
    return fig(s, 180, h + 4, cap, cap)


def zerlege(a, cap, fig):
    L, P = " ".join(a).split(" > "); L = L.replace("-", "−").split(); P = P.split(); s, x = "", 14 if len(L) > 1 else 40
    for t in L: w = 14 * len(t) + 8; X = x + w / 2; s += T(X, 34, t, 26, INK); x += w + 8
    xs = [X + (i - (len(P) - 1) / 2) * 50 for i in range(len(P))]
    for i, (p, t) in enumerate(zip(xs, P)): s += ln(X, 44, p, 70, G) + "<circle cx='%g' cy='88' r='18' fill='%s' stroke='%s' stroke-width='2'/>" % (p, "#dceee3" if i else "#fdeccb", INK) + T(p, 95, t, 19, INK)
    return fig(s, int(max(x, xs[-1] + 24)), 110, cap, cap)


def stellen(a, cap, fig):
    P = [x.split() for x in " ".join(a).split(" / ")]; w, s = 62, ""; C = ("#f3b0a6", "#f7d488", "#b9dfb6", "#a9cdf0", "#d5bdea", "#f3d0b0", "#cfe3d6")
    for j, t in enumerate(P[0]):
        s += rc(4 + j * w, 4, w, 32, C[(j - len(P[0])) % 7], INK, 2) + T(4 + j * w + w / 2, 27, t, 18, INK)
        for i, r in enumerate(P[1:]): s += rc(4 + j * w, 36 + 34 * i, w, 34, "#fff", INK, 2) + (T(4 + j * w + w / 2, 60 + 34 * i, r[j], 21, INK) if r[j] != "." else "")
    return fig(s, 8 + w * len(P[0]), 40 + 34 * (len(P) - 1), cap, cap)


def karo(a, cap, fig):
    """on squared paper: one digit in each square"""
    q = 26; e = " ".join(a); op = re.search(r" ([+\-x:~]) ", e)[1]; N = [int(x) for x in re.split(r" [+\-x:~] ", e)]; cells, lines, small = [], [], []
    put = lambda c, r, t, col=INK: cells.append((c, r, str(t), col))
    if op == "~":                                          # Entbündeln: the new values above the crossed-out digits
        A, B2 = str(N[0]), str(N[1]); W = len(A) + 1; D = [int(d) for d in A[::-1]]; E = [int(d) for d in B2[::-1]] + [0] * (len(A) - len(B2)); D0 = D[:]
        for p in range(len(D)):
            if D[p] < E[p]:
                j = p + 1
                while D[j] == 0: j += 1
                D[j] -= 1
                for m in range(j - 1, p, -1): D[m] += 9
                D[p] += 10
        for i, d in enumerate(A):
            put(1 + i, 1, d); v = D[len(A) - 1 - i]
            if v != int(d): put(1 + i, 0, v, R); lines.append((1.22 + i, 1.82, 1.78 + i, 1.2))
        for i, d in enumerate(B2): put(W - len(B2) + i, 2, d)
        put(0, 2, "−"); lines.append((0, 3, W, 3)); t = str(N[0] - N[1])
        for i, d in enumerate(t): put(W - len(t) + i, 3, d, G)
        cols, rows = W, 4
    elif op in "+-":
        W = max(len(str(x)) for x in N + [sum(N) if op == "+" else N[0]]) + 1; res = sum(N) if op == "+" else N[0] - N[1]
        for r, v in enumerate(N):
            for i, d in enumerate(str(v)): put(W - len(str(v)) + i, r, d)
            if r: put(0, r, "+" if op == "+" else "−")
        k = 0; n = len(N)
        for p in range(W):
            D = [v // 10 ** p % 10 for v in N]
            if op == "+": t = sum(D) + k; k = t // 10
            else: k = 1 if D[0] < D[1] + k else 0
            if k: small.append((W - 2 - p, n - 1, k))
        lines.append((0, n, W, n)); 
        for i, d in enumerate(str(res)): put(W - len(str(res)) + i, n, d, G)
        cols, rows = W, n + 1
    elif op == "x":
        x, y = N; A, Bb = str(x), str(y); L = len(A) + 1 + len(Bb)
        for i, d in enumerate(A): put(i, 0, d)
        put(len(A), 0, "·")
        for i, d in enumerate(Bb): put(len(A) + 1 + i, 0, d)
        off = max(0, len(str(x * y)) - L); r = 1; lines.append((-off, 1, L, 1))
        for i, d in enumerate(Bb):
            t = str(x * int(d)); e0 = len(A) + 1 + i
            for j, z in enumerate(t): put(e0 - len(t) + 1 + j, r, z, G if len(Bb) == 1 else INK)
            r += 1
        if len(Bb) > 1:
            lines.append((-off, r, L, r)); t = str(x * y)
            for j, z in enumerate(t): put(L - len(t) + j, r, z, G)
            r += 1
        cells = [(c + off, rr, t, col) for c, rr, t, col in cells]; lines = [(a0 + off, b, c + off, d) for a0, b, c, d in lines]; cols, rows = L + off, r
    else:
        x, y = N; A = str(x); s0 = A + ":" + str(y) + "="
        for i, d in enumerate(s0): put(i, 0, d)
        qn = str(x // y)
        for i, d in enumerate(qn): put(len(s0) + i, 0, d, G)
        end = len(s0) + len(qn)
        if x % y:
            put(end, 0, "R", INK); put(end + 1, 0, x % y, INK); end += 2
        r, cur, st = 1, 0, 0
        for i, d in enumerate(A):
            cur = cur * 10 + int(d)
            if not st and cur < y: continue
            if st:
                for j, z in enumerate(str(cur) if cur > 9 or True else ""): put(i - len(str(cur)) + 1 + j, r - 1, z)
            p = cur // y * y; w = max(len(str(cur)), len(str(p)))
            put(i - w, r, "−") if i - w >= 0 else None
            for j, z in enumerate(str(p)): put(i - len(str(p)) + 1 + j, r, z)
            lines.append((max(0, i - w + (0 if i - w >= 0 else 1)), r + 1, i + 1, r + 1)); r += 2; cur -= p; st = 1
        for j, z in enumerate(str(cur)): put(len(A) - len(str(cur)) + j, r - 1, z)
        cols, rows = end, r
    W, H = cols + 2, rows + 1
    s = "<rect x='1' y='1' width='%d' height='%d' fill='#fff' stroke='#9db7cf'/>" % (W * q, H * q) + "".join("<path d='M%d 1V%d' stroke='#c5d8ea' stroke-width='1'/>" % (1 + i * q, 1 + H * q) for i in range(1, W)) + "".join("<path d='M1 %dH%d' stroke='#c5d8ea' stroke-width='1'/>" % (1 + i * q, 1 + W * q) for i in range(1, H))
    o = q + 1; ty = q // 2 + 1
    s += "".join(T(o + (c + .5) * q, ty + r * q + 20, t, 20, col) for c, r, t, col in cells) + "".join(ln(o + x * q, ty + y * q, o + X * q, ty + Y * q, INK, 2.4) for x, y, X, Y in lines) + "".join(T(o + (c + .85) * q, ty + r * q + 24, str(k), 11, R) for c, r, k in small)
    return fig(s, W * q + 2, H * q + 2, cap, cap)


def reihe(a, cap, fig):
    import guide_sci
    s, W, P = "", 0, " ".join(a).split(" / ")
    for r, p in enumerate(P):
        k, n = p.split(); m = re.match(r"(\d+)(?:([-+])(\d+))?$", n); u, o, v = int(m[1]), m[2], int(m[3] or 0); y = 26 + 50 * r
        t = u + v if o == "+" else u
        for i in range(t):
            x = 24 + 42 * i + (20 if o == "+" and i >= u else 0); s += guide_sci.icon(k, x, y, .42); W = max(W, x + 24)
            if o == "-" and i >= u - v: s += ln(x - 15, y + 15, x + 15, y - 15, R, 3.5)
    return fig(s, int(W), 50 * len(P) + 4, cap, cap)


def feld(a, cap, fig):
    n = int(a[0]); s = ""
    for i in range(100):
        s += "<circle cx='%d' cy='%d' r='7' fill='%s' stroke='#7a8a80' stroke-width='1'/>" % (14 + i % 10 * 19 + (i % 10 > 4) * 9, 14 + i // 10 * 19 + (i > 49) * 9, "#d6453b" if i < n else "#fff")
    return fig(s, 210, 210, cap, cap)


def strich(a, cap, fig):
    P = " ".join(a).split(" / "); H = P[0].split(); Q = [x.rsplit(":", 1) for x in P[1].split()]; m = max(int(v) for _, v in Q); w = 24 + (m + 4) // 5 * 40; s = ""
    X = (4, 112, 112 + w); 
    for x, h, ww in zip(X, H, (108, w, 74)): s += rc(x, 4, ww, 30, "#dceee3", INK, 2) + T(x + ww / 2, 25, h, 15, INK)
    for i, (n, v) in enumerate(Q):
        y = 34 + 34 * i
        for x, ww in zip(X, (108, w, 74)): s += rc(x, y, ww, 34, "#fff", INK, 2)
        s += T(58, y + 23, n.replace("_", " "), 15, INK) + T(X[2] + 37, y + 24, v, 18, INK)
        for j in range(int(v)):
            g = X[1] + 16 + j // 5 * 40
            s += ln(g - 4, y + 25, g + 26, y + 9, O, 2.8) if j % 5 == 4 else ln(g + j % 5 * 7, y + 7, g + j % 5 * 7, y + 27, INK, 2.8)
    return fig(s, X[2] + 78, 40 + 34 * len(Q), cap, cap)


def rects(a, cap, fig):
    q, s, x, H = 18, "", 30, 0
    for t in a:
        P = [tuple(int(v) for v in u.split("x")) for u in t.split("+")]; y = 26; W = max(w for w, _ in P)
        for i, (w, h) in enumerate(P):
            f = "#cfe8d9" if i == 0 else "#f6d9a8"
            s += "".join(rc(x + c * q, y + r * q, q, q, f, "#7fa892", 1) for r in range(h) for c in range(w)) + rc(x, y, w * q, h * q, "none", INK, 2.2)
            s += T(x + w * q / 2, y - 7 if i == 0 else y + h * q + 18, str(w), 14, INK) + T(x - 13, y + h * q / 2 + 5, str(h), 14, INK); y += h * q
        x += W * q + 46; H = max(H, y)
    return fig(s, x - 26, H + (24 if any("+" in t for t in a) else 10), cap, cap)


FIG = {"rects": rects, "feld": feld, "reihe": reihe, "strich": strich, "zwanzig": zwanzig, "tafel": tafel, "mauer": mauer, "haus": haus, "zerlege": zerlege, "stellen": stellen, "karo": karo}
ANS = {"de": "Lösung:", "at": "Lösung:", "ch": "Lösung:", "fr": "Réponse\u00a0:", "es": "Respuesta:", "br": "Resposta:", "it": "Risposta:", "ar": "Respuesta:", "id": "Jawaban:", "vn": "Đáp án:", "tr": "Cevap:", "nl": "Antwoord:", "pl": "Odpowiedź:", "se": "Svar:", "no": "Svar:", "dk": "Svar:"}
OUT = {"de": "Ausgabe", "at": "Ausgabe", "ch": "Ausgabe", "fr": "Affichage", "es": "Salida", "br": "Saída", "it": "Risultato", "ar": "Salida", "id": "Keluaran", "vn": "Kết quả", "tr": "Çıktı", "nl": "Uitvoer", "pl": "Wynik", "se": "Utskrift", "no": "Utskrift", "dk": "Udskrift"}      # what a program shows (guide_cs.py)
WORD = {"de": {"Yes": "Ja", "No": "Nein", "AND": "UND", "OR": "ODER", "NOT": "NICHT", "hundreds": "H", "tens": "Z", "ones": "E", "thousands": "T", "triangular prism": "Dreiecksprisma", "half of the circumference": "halber Umfang", "impossible": "unmöglich", "unlikely": "selten", "equal": "halb/halb", "likely": "oft", "certain": "sicher", "cube": "Würfel", "cuboid": "Quader", "sphere": "Kugel", "cylinder": "Zylinder", "cone": "Kegel", "pyramid": "Pyramide", "prism": "Prisma"}}


import guide_fr, guide_es, guide_br, guide_it
WORD["fr"] = guide_fr.WORD; WORD["es"] = guide_es.WORD; WORD["br"] = guide_br.WORD; WORD["it"] = guide_it.WORD; import guide_ar; WORD["ar"] = guide_ar.WORD; import guide_id; WORD["id"] = guide_id.WORD; import guide_vn; WORD["vn"] = guide_vn.WORD; import guide_tr; WORD["tr"] = guide_tr.WORD; import guide_nl; WORD["nl"] = guide_nl.WORD; import guide_pl; WORD["pl"] = guide_pl.WORD; import guide_se; WORD["se"] = guide_se.WORD; import guide_no; WORD["no"] = guide_no.WORD; import guide_dk; WORD["dk"] = guide_dk.WORD; import guide_ch; WORD["ch"] = guide_ch.WORD; import guide_at; WORD["at"] = {**WORD["de"], **guide_at.WORD}
_FAM = [{"gr": 1, "zł": 100}, {"mm": 1, "cm": 10, "dm": 100, "m": 1000, "km": 10**6}, {"ct": 1, "€": 100}, {"mg": 1, "g": 1000, "kg": 10**6, "t": 10**9}, {"ml": 1, "cl": 10, "l": 1000, "hl": 10**5}, {"s": 1, "min": 60, "h": 3600}]


def _units(x):
    """different units of one kind in one sum: everything in the smallest one (3 € + 30 ct = 3.30 €)"""
    for F in _FAM:
        u = "|".join(sorted(F, key=len, reverse=True)); q = re.compile(r"(?<![\d.])(\d+(?:\.\d+)?) ?(%s)(?![\w²³/])" % u)
        def one(part):
            b = [F[m.group(2)] for m in q.finditer(part)]
            if "=" not in part or len(set(b)) < 2 or "/h" in part: return part
            w = lambda m: "%.10g" % (float(m.group(1)) * F[m.group(2)] / min(b))
            part = re.sub(r"(?<![\d.])(\d+(?:\.\d+)?) ?(%s) (\d+(?:\.\d+)?) ?(%s)(?![\w²³/])" % (u, u), lambda m: "%.10g" % ((float(m.group(1)) * F[m.group(2)] + float(m.group(3)) * F[m.group(4)]) / min(b)), part)
            return q.sub(w, part)
        x = "".join(one(t) for t in re.split(r"((?:[.;:!?] |, |\|))", x))
    return x


def join(src):
    """12 345 -> 12345, 2,5 -> 2.5, 3 · 4 -> 3 × 4, 12 : 3 -> 12 ÷ 3, so that the sums can be checked (points are (3|4))"""
    def j(x):
        if "’" in x or "Fr." in x or "Rp." in x: x = re.sub(r"(?<=\d) (Fr|Rp)\.(?= [A-ZÄÖÜ]|$)", lambda m: (" €." if m[1] == "Fr" else " ct."), re.sub(r"(?<=\d)’(?=\d{3})", "", x)); x = re.sub(r"(?<=\d) Fr\.", " €", x); x = re.sub(r"(?<=\d) Rp\.", " ct", x)      # Switzerland
        if " godz." in src: x = re.sub(r"\b\d{1,2}:\d\d\b|\d+ godz\.", "x", x)      # 17:30, 3 godz. (Polish)
        x = re.sub(r"(?<=\d),(?=\d)", ".", _G.sub(lambda m: m.group(0).replace(" ", ""), x)).replace(" · ", " × ")
        x = re.sub(r"(?<=[\d)}]) : (?=[\d({])", " ÷ ", x); x = re.sub(r"(?<=\d) \(dư (\d+)\)", r" R \1", x); x = _units(re.sub(r"(?<=\d) (?:r\.|Rest|rest|y resto|con resto|e resto|sisa) (?=\d)", " R ", x))
        x = re.sub(r"(?<=\d) %", "%", re.sub(r"\b(?:sin|sen|cos|tan|tg|lg|log|ln)[ (]\d[\d.]*[°)]*", "x", re.sub(r"[A-Za-z][′″]\([^()]*\)", "x", x)))
        return re.sub(r"(?<=\d) ?(?:€|zł|gr|đồng|ct|km|cm|mm|dm|m|kg|g|t|ml|l|h|min|s|°)(?![\w²³/])", "", x)
    return "\n".join(l[:l.index("|")] + j(l[l.index("|"):]) if l[:1] == "!" and "|" in l else l if l[:1] == "!" else j(l) for l in src.split("\n"))


def tidy(h, cc, grade=""):
    if cc == "fr": h = guide_fr.space(h)
    h = h.replace("<span class='ct'>Output</span>", "<span class='ct'>%s</span>" % OUT[cc])
    h = re.sub(r"(?<=>)[^<]+", lambda m: _G.sub(lambda k: k.group(0).replace(" ", "\u00a0"), m.group(0)), h)
    h = re.sub(r"(?<=>)[^<]+", lambda m: re.sub(r"(?<=\d) (?=(?:°C|%|€|Fr\.|Rp\.|k?m/h|m/s|[ckmdnµ]?m[²³]?|[kmµ]?g|[mc]?l|m?s|min|h|[kM]?[JWNV]|Hz|m?A|Pa|bar|dB|Ω)(?![\w/]))", "\u00a0", m.group(0)), h)   # a number stays with its unit
    h = re.sub(r"(<p class='sn-ex-a'>)(?!%s)" % ANS[cc], lambda m: m.group(1) + ANS[cc] + " ", h)
    h = re.sub(r"(?<=>)[^<]+", lambda m: re.sub(r"(?<![\d,.] )(?<![\d,.])(\d{1,4}|\?)[ \u00a0]([+−·:×÷])[ \u00a0](\d{1,4}|\?)[ \u00a0]=[ \u00a0](\d{1,4}|\?)(?!\d)", "\\1\u00a0\\2\u00a0\\3\u00a0=\u00a0\\4", m.group(0)), h)
    w = WORD.get(cc, {}); px = [False]; clk = [False]      # px: a bit pattern (10001) is not the number 10 001
    def f(t):
        if cc == "ch":      # 4’500, 2.5, 3 × 4 (Gymnasium 3 · 4), 5 Fr., 50 Rp.
            t = re.sub(r"(?<![\d,.])[1-9]\d{0,2}(?:,\d{3})+(?![\d,])", lambda m: m.group(0).replace(",", "’"), t); t = t.replace(" ÷ ", " : ")
            if grade[:3] == "gym": t = t.replace("×", "·")
            if re.fullmatch(r"[+−]?\d{4,}", t) and not re.fullmatch(r"[01]+|0\d+", re.sub(r"^[+−]", "", t).replace("1000", "2")) and (not 1400 < int(t.strip("+−")) < 2100 or px[0] is None and int(t.strip("+−")) % 50 == 0): t = (t[0] if t[0] in "+−" else "") + "{:,}".format(int(t.strip("+−"))).replace(",", "’")
            t = re.sub(r"^€(\d[\d.]*)$", "\\1\u00a0Fr.", t); t = re.sub(r"^(\d+)c$", "\\1\u00a0Rp.", t)
            return w.get(t.strip(), t)
        t = re.sub(r"(?<![\d,.])[1-9]\d{0,2}(?:,\d{3})+(?![\d,])", lambda m: m.group(0).replace(",", "") if len(m.group(0)) < 6 and cc not in ("br", "fr", "id", "tr", "dk") else m.group(0).replace(",", "\x01" if cc in ("br", "ar", "id", "tr", "nl", "dk") else "\u00a0"), t)
        if cc in ("ar", "id", "tr", "nl", "dk"): t = re.sub(r"(?<![\d.,])[1-9]\d{0,2}(?:\.\d{3})+(?![\d.])", lambda m: m.group(0).replace(".", "\x03"), t)      # 12.500 is a number with thousands
        if cc in ("id", "tr", "dk"): t = re.sub(r"(?<![\d.,])([012]\d)\.([0-5]\d)(?![\d.])", "\\1\x03\\2", t)      # pukul 08.45
        t = re.sub(r"(?<![\d.])(\d+)\.(\d+)(?![\d.]*\.?\d)", r"\1,\2", t)
        if cc in ("de", "at", "ch", "pl", "no", "dk") or cc == "se" and not re.match("forsk|arskurs-[1-6]", grade): t = t.replace("×", "·").replace(" ÷ ", " : ")
        if cc in ("it", "ar", "id", "vn", "nl", "se"): t = t.replace(" ÷ ", " : ")
        if cc in ("ar", "id", "tr", "nl", "dk"): t = t.replace("\x01", ".").replace("\x03", ".")
        if cc == "fr" and re.fullmatch(r"\d{4,}", t) and not (re.fullmatch(r"[01]+", t) and (px[0] or not re.fullmatch(r"10+", t))) and not 1400 < int(t) < 2100: t = "{:,}".format(int(t)).replace(",", "\u00a0")
        if cc in ("se", "no") and re.fullmatch(r"[+−]?\d{4,}", t) and not re.fullmatch(r"[01]+|0\d+", re.sub(r"^[+−]", "", t).replace("1000", "2")) and (not 1400 < int(t.strip("+−")) < 2100 or px[0] is None and int(t) % 50 == 0): t = (t[0] if t[0] in "+−" else "") + "{:,}".format(int(t.strip("+−"))).replace(",", "\u00a0")
        if cc in ("br", "id", "tr", "dk") and re.fullmatch(r"\d{4,}", t) and not (re.fullmatch(r"[01]+", t) and (px[0] or not re.fullmatch(r"10+", t))) and (not 1400 < int(t) < 2100 or px[0] is None and int(t) % 50 == 0): t = "{:,}".format(int(t)).replace(",", ".")
        if cc == "nl" and re.fullmatch(r"\d{5,}", t) and not (re.fullmatch(r"[01]+", t.replace("10000", "2")) or t[0] == "0"): t = "{:,}".format(int(t)).replace(",", ".")
        if cc in ("id", "tr", "nl", "dk"): t = re.sub(r"^(\d{1,2}):(\d\d)$", r"\1.\2", t.replace("\x01", "."))
        if cc in ("se", "no"): t = re.sub(r"^(\d{1,2}):(\d\d)$", r"\1.\2", t)
        if cc == "br": t = t.replace("\x01", "."); t = re.sub(r"^(\d{1,2}):(\d\d)$", lambda m: m[1] + "h" + ("" if m[2] == "00" else m[2]), t)
        if cc == "vn": t = re.sub(r"^(\d{1,2}):(\d\d)$", lambda m: m[1] + " giờ" + ("" if m[2] == "00" else " " + m[2] + (" phút" if clk[0] else "")), t)
        if cc == "vn" and re.fullmatch(r"[+−]?\d{5,}", t) and not re.fullmatch(r"[01]+", t.strip("+−").replace("10000", "2")): t = (t[0] if t[0] in "+−" else "") + "{:,}".format(int(t.strip("+−"))).replace(",", "\u00a0")
        if cc == "fr": t = re.sub(r"^(\d{1,2}):(\d\d)$", lambda m: m[1] + "\u00a0h" + ("" if m[2] == "00" else "\u00a0" + m[2]), t)
        if cc == "tr": t = re.sub(r"(?<![\d,.])(\d{1,3})[\u00a0\u202f](?=\d{3}(?!\d))", r"\1.", t)
        if cc == "tr": t = re.sub(r"(?<![\d%])(\d+(?:,\d+)?)[ \u00a0]?%", r"%\1", t)
        if cc == "nl": t = re.sub(r"^€ ?(\d+)$", "€\u00a0\\1", t); t = re.sub(r"(?<![\d,.])(\d{1,3})[\u00a0\u202f](?=\d{3}(?!\d))", r"\1.", t)
        else: t = re.sub(r"^€(\d+)$", "\\1\u00a0€", t)
        t = re.sub(r"^(\d+)c$", "\\1\u00a0" + ("ct" if cc == "de" else "c"), t)
        return w.get(t.strip(), t)
    def svg(v):
        clk[0] = "<circle" in v.group(1)      # a clock face
        px[0] = "picture made of pixels" in v.group(1) or (None if cc in ("br", "id", "tr", "se", "no", "dk", "ch") and re.search(r">[1-9]?0?00<|>0</text>", v.group(1)) else False)      # br, None: an axis with 0, so 1500 is a number and not a year
        x = re.sub(r"(<text[^>]*>)([^<]*)", lambda m: m.group(1) + f(m.group(2)), v.group(1))
        c = re.sub(r"<[^>]+>", "", v.group(2)).replace("'", "’").strip()      # the picture is read out with its caption, in the language of the page
        return re.sub(r"aria-label='[^']*'", lambda m: "aria-label='%s'" % c if c else m.group(0), x, count=1) + "<figcaption>" + v.group(2)
    return re.sub(r"(<svg(?:(?!</svg>).)*</svg>)<figcaption>((?:(?!</figcaption>).)*)", svg, h, flags=re.S)
