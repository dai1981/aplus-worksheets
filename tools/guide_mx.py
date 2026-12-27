# -*- coding: utf-8 -*-
"""
Pictures of the Mexican classroom (used by guide.py). In mx/ write 4 536, 12 345, 2.5, 12 ÷ 3, $25, $3.50, “ … ”, ¿ ? ¡ !
  !cuenta 367 + 258 / 503 - 178 / 34 x 26 / 3.5 + 1.25 | c   written sum (C D U on top, «llevo una» in circles, loans crossed out, partial products)
  !galera 785 5 | c             Mexican division: the divisor outside, the quotient on the roof, only the remainders;  !galera 87 5 2 = two decimals
  !pesos 200 50 10 5 1 50c | c  billetes ($20 $50 $100 $200 $500 $1 000 -> write 1000) and coins (1 2 5 10 20m = coin of $20, 50c)
  !maya 7 13 20 45 | c          Mayan numerals (dot, bar, shell), levels from the top, the value under each one
  !papel R B R B ? | c          a string of papel picado: colours R B G O P Y, ? = empty flag, R* = with a star cut out, Ro = circle
  !mes 9/2026 15 16 | c         one month, Sunday first (D L M M J V S), days marked
  !canastas 3 4 N | c           3 baskets with 4 pieces of fruit each (N naranja, L limón, J jitomate, A aguacate, M mango)
  !tira 1 10 3 7 | c            number track;   !lugar UM C D U / 4 5 3 6 | c  place value"""
import calendar, datetime, re
import guide_fr as F, guide_es as S, guide_eu as E
from guide_ca import T
INK, R, B, G, O = F.INK, F.R, F.B, F.G, F.O
rc, ln = F.rc, F.ln


def cuenta(a, cap, fig):
    h = S.UP(F.posee([x.replace(".", ",") for x in a] + (["cassage"] if "-" in a else []), cap, fig))
    return h.replace(">,</text>", ">.</text>")


def galera(a, cap, fig):
    A, b, d = a[0], a[1], int(a[2]) if len(a) > 2 else 0; q = 28; x0 = 14 + 16 * len(b); n = len(A); dig = A + "0" * d; dv = int(b); s = T(8 + 8 * len(b), 72, b, 25, B)
    X = lambda i: x0 + 24 + q * i + (12 if d and i >= n else 0)
    s += "".join(T(X(i), 72, z, 25, INK if i < n else "#a9a197") for i, z in enumerate(dig)); cur, y, st = 0, 72, 0
    if d: s += T(X(n) - 20, 74, ".", 27, O) + T(X(n) - 20, 34, ".", 27, O)
    for i, z in enumerate(dig):
        cur = cur * 10 + int(z)
        if not st and cur < dv and i < n - 1: continue
        k = cur // dv; s += T(X(i), 32, str(k), 25, O); cur -= k * dv; y += 31; t = str(cur); last = i == len(dig) - 1
        s += "".join(T(X(i - len(t) + 1 + j), y, u, 24, G if last else INK) for j, u in enumerate(t))
        if not last: s += T(X(i + 1), y, dig[i + 1], 24, B)
        st = 1
    W = X(len(dig) - 1) + 20
    s += "<path d='M%g 82Q%g 62 %g 44L%g 44' stroke='%s' stroke-width='2.6' fill='none'/>" % (x0, x0 + 9, x0 + 2, W, INK)
    return fig(s, W + 8, y + 14, cap, cap)


COIN = {"1": (19, "#dcd9cf", "#e5c257"), "2": (21, "#e5c257", "#dcd9cf"), "5": (24, "#dcd9cf", "#e5c257"), "10": (27, "#e5c257", "#dcd9cf"), "20m": (30, "#e5c257", "#dcd9cf"), "50c": (16, "#dcd9cf", "#dcd9cf")}
BILL = {"20": "#bfe0c4", "50": "#e3c1e2", "100": "#f2b7a6", "200": "#b7d8b0", "500": "#b3cdea", "1000": "#cfc3dd"}
def pesos(a, cap, fig):
    s, x, W, y = "", 6, 0, 34
    for t in a:
        n = t in BILL; w = 104 if n else 2 * COIN[t][0]
        if x > 6 and x + w > 470: W = max(W, x); x = 6; y += 66
        if n: s += rc(x, y - 25, 104, 50, BILL[t], INK, 2, 5) + rc(x + 5, y - 20, 94, 40, "none", "#fff", 1.6, 3) + T(x + 52, y + 7, "$" + (t if t != "1000" else "1,000"), 21)
        else:
            r, c, e = COIN[t]; s += "<circle cx='%g' cy='%g' r='%g' fill='%s' stroke='%s' stroke-width='2'/><circle cx='%g' cy='%g' r='%g' fill='%s' stroke='%s' stroke-width='.8'/>" % (x + r, y, r, e, INK, x + r, y, r - 5, c, INK) + T(x + r, y + 5.5, "50¢" if t == "50c" else "$" + t.rstrip("m"), 12 if t == "50c" else 15)
        x += w + 9
    return fig(s, int(max(W, x)), y + 34, cap, cap)


def maya(a, cap, fig):
    s, x, H = "", 8, 0; L = []
    for t in a:
        v = int(t); z = []
        while 1:
            z.insert(0, v % 20); v //= 20
            if not v: break
        L.append((t, z)); H = max(H, len(z))
    for t, z in L:
        for i, k in enumerate(z):
            y = 8 + (H - len(z) + i) * 66; s += rc(x, y, 84, 62, "#fbf3e2" if i % 2 == 0 else "#eef4ea", INK, 1.6, 6); cx = x + 42; b, p = k // 5, k % 5
            if not k: s += "<path d='M%g %gq32 -26 64 0q-32 26 -64 0Z' fill='#f3cf97' stroke='%s' stroke-width='2.2'/><path d='M%g %gl8 -8M%g %gl0 -13M%g %gl-8 -8' stroke='%s' stroke-width='2'/>" % (cx - 32, y + 31, INK, cx - 14, y + 33, cx, y + 36, cx + 14, y + 33, INK); continue
            h = b * 12 + (12 if p else 0); yy = y + 31 - h / 2
            for j in range(p): s += "<circle cx='%g' cy='%g' r='4.6' fill='%s'/>" % (cx + (j - (p - 1) / 2) * 15, yy + 5, R)
            for j in range(b): s += rc(cx - 30, yy + (12 if p else 0) + j * 12 + 1.5, 60, 7.5, G, INK, 1, 2)
        s += T(x + 42, 8 + H * 66 + 18, t, 18); x += 94
    return fig(s, x, H * 66 + 36, cap, cap)


C6 = {"R": "#e0457b", "B": "#3b8fd1", "G": "#3fa35c", "O": "#f08a2c", "P": "#8d5bb5", "Y": "#f2c230"}
def papel(a, cap, fig):
    w = 50; n = len(a); p = min(n, 9); s = ""
    for i, t in enumerate(a):
        x, y = 8 + i % p * (w + 5), 12 + i // p * 84
        if i % p == 0: s += ln(2, y, 14 + min(p, n - i) * (w + 5), y, INK, 2)
        k = t[0]; bot = "l0 50" + "".join("l-5 9l-5 -9" for _ in range(5)) + "Z"
        s += "<path d='M%g %gl%g 0%s' fill='%s' stroke='%s' stroke-width='1.8'%s/>" % (x, y, w, bot, C6.get(k, "#fff"), INK, " stroke-dasharray='5 4'" if k == "?" else "")
        cx, cy = x + w / 2, y + 27
        if k == "?": s += T(cx, cy + 8, "?", 24)
        elif t.endswith("*"): s += "<path d='M%g %gl4 9 10 1 -8 7 3 10 -9 -6 -9 6 3 -10 -8 -7 10 -1Z' fill='#fff'/>" % (cx, cy - 15)
        elif t.endswith("o"): s += "<circle cx='%g' cy='%g' r='10' fill='#fff'/>" % (cx, cy)
        else: s += "".join("<path d='M%g %gl6 7 -6 7 -6 -7Z' fill='#fff'/>" % (cx + d, cy - 9 + (0 if d else 6)) for d in (-14, 0, 14))
    return fig(s, 12 + p * (w + 5), 16 + ((n - 1) // p + 1) * 84, cap, cap)


MES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
def mes(a, cap, fig):
    m, y0 = map(int, a[0].split("/")); K = {int(v) for v in a[1:]}; f = (datetime.date(y0, m, 1).weekday() + 1) % 7; n = calendar.monthrange(y0, m)[1]; w, h = 42, 30
    s = rc(4, 4, 7 * w, 30, "#0b6e4f", INK, 1.6) + T(4 + 3.5 * w, 25, "%s de %d" % (MES[m - 1], y0), 17, "#fff")
    for i, d in enumerate("DLMMJVS"): s += rc(4 + i * w, 34, w, 26, "#fbe6b0", INK, 1.2) + T(4 + i * w + w / 2, 53, d, 15, R if i == 0 else INK)
    for i in range((f + n + 6) // 7 * 7):
        d = i - f + 1; x, y = 4 + i % 7 * w, 60 + i // 7 * h; ok = 0 < d <= n
        s += rc(x, y, w, h, "#fff" if ok else "#eee9df", INK, 1.1)
        if d in K: s += "<circle cx='%g' cy='%g' r='13' fill='#ffd98a' stroke='%s' stroke-width='2'/>" % (x + w / 2, y + h / 2, R)
        if ok: s += T(x + w / 2, y + 21, str(d), 15, R if i % 7 == 0 else INK)
    return fig(s, 8 + 7 * w, 64 + (f + n + 6) // 7 * h, cap, cap)


FRU = {"M": ("#f5b82e", "#b9770e"), "N": ("#f08a2c", "#c9620f"), "L": ("#8cc152", "#4f7f22"), "J": ("#e0452f", "#9c2414"), "A": ("#4b6b3a", "#2c4420")}
def canastas(a, cap, fig):
    n, k = int(a[0]), int(a[1]); c = FRU[a[2] if len(a) > 2 else "N"]; w, p = 92, min(n, 5); s = ""
    for i in range(n):
        x, y = 6 + i % p * w, 10 + i // p * 88; per = 4 if k > 6 else 3; rows = (k + per - 1) // per
        for j in range(k):
            r = j // per; m = min(per, k - r * per); s += "<circle cx='%g' cy='%g' r='9' fill='%s' stroke='%s' stroke-width='1.8'/>" % (x + 41 + (j % per - (m - 1) / 2) * 19, y + 34 - r * 17, c[0], c[1])
        s += "<path d='M%g %gl78 0 -10 32 -58 0Z' fill='#d9a65a' stroke='%s' stroke-width='2'/>" % (x + 2, y + 40, INK) + "".join("<path d='M%g %gl%g 0' stroke='#8a5a1f' stroke-width='1.6'/>" % (x + 5 + d * .33, y + 40 + d, 72 - d * .66) for d in (10, 20))
    return fig(s, 8 + p * w, 6 + ((n - 1) // p + 1) * 88, cap, cap)


def tira(a, cap, fig):
    lo, hi = int(a[0]), int(a[1]); C = {int(x) for x in a[2:]}; w, p = (31, 10) if hi < 1000 else (43, 8); s = ""; n = hi - lo + 1
    for i in range(n):
        x, y, v = 4 + i % p * w, 4 + i // p * 40, lo + i; s += rc(x, y, w, 32, "#ffd98a" if v in C else "#eef4ea", INK, 1.6, 4) + T(x + w / 2, y + 22, str(v), 15, R if v in C else INK)
    return fig(s, 8 + min(n, p) * w, 4 + ((n - 1) // p + 1) * 40, cap, cap)


FIG = {"cuenta": cuenta, "galera": galera, "pesos": pesos, "maya": maya, "papel": papel, "mes": mes, "canastas": canastas, "tira": tira, "lugar": S.valor}
WORD = dict(S.WORD); WORD.update({"cuboid": "prisma rectangular", "écart": "diferencia"})
NB = "\u00a0"


def tidy(h):
    h = h.replace("<span class='ct'>Output</span>", "<span class='ct'>Salida</span>"); txt = lambda f, x: re.sub(r"(?<=>)[^<]+", lambda m: f(m.group(0)), x)
    h = txt(lambda t: E._G.sub(lambda k: k.group(0).replace(" ", NB), t), h)
    h = txt(lambda t: re.sub(r"(?<=\d) (?=(?:°C|%|k?m/h|m/s|[ckmdnµ]?m[²³]?|[kmµ]?g|[mcd]?L|m?s|min|h|[kM]?[JWNV]|Hz|m?A|Pa|atm|dB|Ω)(?![\w/]))", NB, t), h)
    h = re.sub(r"(<p class='sn-ex-a'>)(?!Respuesta:)", r"\1Respuesta: ", h)
    h = txt(lambda t: re.sub(r"(?<![\d.] )(?<![\d.])(\d{1,4}|\?)[ \u00a0]([+−×÷])[ \u00a0](\d{1,4}|\?)[ \u00a0]=[ \u00a0](\d{1,4}|\?)(?!\d)", "\\1\u00a0\\2\u00a0\\3\u00a0=\u00a0\\4", t), h)
    def f(t):
        t = re.sub(r"(?<![\d,.])([$−]?[1-9]\d{0,2}(?:,\d{3})+)(?![\d,])", lambda m: m.group(1).replace(",", NB), t)
        return WORD.get(t.strip(), t)
    def svg(v):
        bits = "picture made of pixels" in v.group(1)
        x = re.sub(r"(<text[^>]*>)([^<]*)", lambda m: m.group(1) + (m.group(2) if bits else f(m.group(2))), v.group(1)); c = re.sub(r"<[^>]+>", "", v.group(2)).replace("'", "’").strip()
        return re.sub(r"aria-label='[^']*'", lambda m: "aria-label='%s'" % c if c else m.group(0), x, count=1) + "<figcaption>" + v.group(2)
    return re.sub(r"(<svg(?:(?!</svg>).)*</svg>)<figcaption>((?:(?!</figcaption>).)*)", svg, h, flags=re.S)


def join(src):
    """12 345 -> 12345 and no units, so that the sums can be checked"""
    def j(x):
        x = E._G.sub(lambda m: m.group(0).replace(" ", ""), x).replace(" · ", " × ")
        x = E._units(re.sub(r"(?<=\d) (?:y )?(?:residuo|sobran?|quedan?) (?=\d)", " R ", x))
        x = re.sub(r"(?<=\d) %", "%", re.sub(r"\b(?:sen|cos|tan|log|ln)[ (]\d[\d.]*[°)]*", "x", re.sub(r"[A-Za-z][′″]\([^()]*\)", "x", x)))
        return re.sub(r"(?<=\d) ?(?:pesos|km|cm|mm|dm|m|kg|g|t|mL|L|h|min|s|°)(?![\w²³/])", "", x)
    return "\n".join(l[:l.index("|")] + j(l[l.index("|"):]) if l[:1] == "!" and "|" in l else l if l[:1] == "!" else j(l) for l in src.split("\n"))
