# -*- coding: utf-8 -*-
"""
Pictures of the Korean classroom (used by guide.py) and the way of writing in kr/: 4536 (four digits without a comma), 12,345, 2.5, 17 ÷ 5 = 3…2, 3500원, 8시 30분, ‘ … ’
  !won 5000 1000 500 100 50 10 | c            지폐와 동전
  !yut 도 개 걸 윷 모 | c                      윷가락 (평평한 면이 위로 온 개수)
  !sero 348 + 275 / !sero 632 - 257 / !sero 37 x 24 / !sero 2.5 + 1.37 | c      세로셈: 받아올림은 빨간 작은 수, 받아내림은 지우고 다시 쓴 수
  !nanum 96 4 | c                             나눗셈의 세로셈 (몫은 위에)
  !gareu 8 5 3 | c                            모으기와 가르기: 위의 수와 아래의 두 수 (_ 는 빈칸); / 로 여러 개
  !dal 2027 5 5 8 | c                         달력: 연도, 월, 색칠할 날
  !muk 10+3 / 20+4 | c                        10개씩 묶음과 낱개 (연결 모형)
  !gonggi 5+2 3 | c                           공깃돌: + 는 색이 다른 돌
Also good in kr/: !tafel 100 23 24 (수 배열표) !reihe apple 5-2 !zerlege 8 + 5 > 2 3 !stellen 백 십 일 / 3 4 5 !ten !blocks !strip !pic kr_…"""
import calendar, re
from guide_ca import T
INK, G, O, R, B, GR = "#2b2b2b", "#006633", "#d98a1f", "#d9483b", "#2f7fc4", "#8a938f"
def rc(x, y, w, h, f, s=INK, sw=2, rx=0): return "<rect x='%g' y='%g' width='%g' height='%g' rx='%g' fill='%s' stroke='%s' stroke-width='%g'/>" % (x, y, w, h, rx, f, s, sw)
def ln(x, y, X, Y, c=INK, w=2.5): return "<path d='M%g %gL%g %g' stroke='%s' stroke-width='%g' fill='none' stroke-linecap='round'/>" % (x, y, X, Y, c, w)
def ci(x, y, r, f, s=INK, sw=2): return "<circle cx='%g' cy='%g' r='%g' fill='%s' stroke='%s' stroke-width='%g'/>" % (x, y, r, f, s, sw)

BILL = {"1000": "#b9cfe6", "5000": "#f0cfa4", "10000": "#bfe0c0", "50000": "#f3dd8d"}
COIN = {"10": (17, "#d99a6c"), "50": (20, "#cfd4d8"), "100": (23, "#cfd4d8"), "500": (26, "#cfd4d8")}
def won(a, cap, fig):
    s, x, W, y = "", 6, 0, 34
    for t in a:
        n = t in BILL; w = 108 if n else 2 * COIN[t][0]
        if x > 6 and x + w > 470: W = max(W, x); x = 6; y += 62
        if n: s += rc(x, y - 25, 108, 50, BILL[t], INK, 2, 4) + "<ellipse cx='%g' cy='%g' rx='14' ry='17' fill='#fff' fill-opacity='.6'/>" % (x + 88, y) + T(x + 40, y + 7, "{:,}".format(int(t)) if int(t) > 9999 else t, 18)
        else: r, f = COIN[t]; s += ci(x + r, y, r, f) + ci(x + r, y, r - 4, "none", "#7a7f83", 1) + T(x + r, y + 5, t, 14)
        x += w + 9
    return fig(s, int(max(W, x)), y + 32, cap, cap)


def yut(a, cap, fig):
    N = {"도": 1, "개": 2, "걸": 3, "윷": 4, "모": 0}; s, x = "", 8
    for t in a:
        for i in range(4):
            up = i < N[t]; s += rc(x + i * 19, 8, 15, 92, "#f3dfb4" if up else "#a8713f", INK, 2, 7)
            if not up: s += "".join("<path d='M%g %gl7 7m0-7l-7 7' stroke='#fff' stroke-width='1.8' fill='none'/>" % (x + i * 19 + 4, q) for q in (24, 48, 72))
        s += T(x + 36, 124, t, 19, G); x += 94
    return fig(s, x - 8, 134, cap, cap)


def sero(a, cap, fig):
    A, op, C = a[0], {"-": "−", "x": "×"}.get(a[1], a[1]), a[2]; q = 24
    if op == "×":
        p, m = int(A), int(C); rows = [(str(p), INK, 0), (str(m), INK, 0)]; parts = [int(d) * p for d in reversed(str(m))]; cr = []
        if len(parts) == 1:
            c = 0
            for i, d in enumerate(reversed(str(p))):
                v = int(d) * m + c; c = v // 10
                if c and i < len(str(p)) - 1: cr.append((i + 1, c))
        body = [(str(v), G, i) for i, v in enumerate(parts)] if len(parts) > 1 else []; res = str(p * m); D = 0
    else:
        D = max(len((v.split(".") + [""])[1]) for v in (A, C)); f = lambda v: v if not D or not v else v
        X, Y = (int(round(float(v) * 10 ** D)) for v in (A, C)); rows = [(A, INK, 0), (C, INK, 0)]; body = []; cr = []; r = X + Y if op == "+" else X - Y; res = str(r).rjust(D + 1, "0"); res = res[:-D] + "." + res[-D:] if D else res
    W = max(len(res), len(A) + (op != "×") * 0, len(C) + 1, len(A) + 1) + 1
    def put(t, y, c, sh=0, size=23):      # right aligned, the decimal points under each other
        o = ""; t = t if not D or "." in t else t; t2 = t.split("."); k = 0
        whole, fr = t2[0], (t2[1] if len(t2) > 1 else "")
        rx = (W - (D + 1 if D else 0)) * q
        for i, ch in enumerate(reversed(whole)): o += T(rx - (i + sh + .5) * q, y, ch, size, c)
        if fr: o += T(rx + .5 * q, y, ".", size, c) + "".join(T(rx + (i + 1.5) * q, y, ch, size, c) for i, ch in enumerate(fr))
        return o
    rx = (W - (D + 1 if D else 0)) * q
    px = lambda i: rx - (i - D + .5) * q if i >= D else rx + (D - i + .5) * q      # column of the i-th digit from the right (all digits)
    s, y = "", 48; s += (put(A + ("" if "." in A else ".") + "0" * (D - len((A.split(".") + [""])[1])), y, GR) if D and op == "−" else "") + put(A, y, INK) + put(C, y + 30, INK) + T(q * .5, y + 30, op, 22, R) + ln(4, y + 40, W * q, y + 40, INK, 2.4); yy = y + 66
    if op == "+":
        c = 0; n = max(len(str(X)), len(str(Y)))
        for i in range(n):
            v = X // 10 ** i % 10 + Y // 10 ** i % 10 + c; c = v // 10
            if c and i < n - 1: s += T(px(i + 1), 20, str(c), 14, R)
    if op == "−":
        d = [X // 10 ** i % 10 for i in range(len(str(X)))]; o = d[:]; 
        for i in range(len(d)):
            if d[i] < Y // 10 ** i % 10:
                j = i + 1
                while d[j] == 0: d[j] = 9; j += 1
                d[j] -= 1; d[i] += 10
        for i in range(len(d)):
            if d[i] != o[i]:
                s += T(px(i), 20, "10" if d[i] == o[i] + 10 else str(d[i]), 14, R)
                if d[i] < o[i] or o[i] == 0: s += ln(px(i) - 9, 47, px(i) + 9, 32, R, 2)
    if op == "×":
        for i, c in cr: s += T(rx - (i + .5) * q, 20, str(c), 14, R)
        for t, c, sh in body: s += put(t, yy, c, sh); yy += 28
        if body: s += ln(4, yy - 18, W * q, yy - 18, INK, 2.4); yy += 8
    s += put(res, yy, G)
    return fig(s, W * q + 6, yy + 12, cap, cap)


def nanum(a, cap, fig):
    A, b = a[0], int(a[1]); q = 24; x0 = len(str(b)) * q * .62 + 20; s = "".join(T(x0 + (i + .5) * q, 66, c, 23) for i, c in enumerate(A))
    s += T(x0 - 14, 66, str(b), 23, INK, a="end") + "<path d='M%g 76q12-16 0-34H%g' stroke='%s' stroke-width='2.4' fill='none'/>" % (x0 - 8, x0 + len(A) * q + 6, INK)
    r, y, st = 0, 66, 0
    for i, c in enumerate(A):
        r = r * 10 + int(c); d = r // b
        if st or d or i == len(A) - 1:
            s += T(x0 + (i + .5) * q, 32, str(d), 23, G)
            if st and i: s += T(x0 + (i + .5) * q, y, c, 23)
            if d:
                m = str(d * b); y += 27; s += "".join(T(x0 + (i - len(m) + 1 + j + .5) * q, y, z, 23, B) for j, z in enumerate(m)) + ln(x0 + (i - len(m) + 1) * q - 2, y + 7, x0 + (i + 1) * q + 2, y + 7, INK, 2)
                y += 30; r -= d * b
                if r or i == len(A) - 1:
                    z = str(r); s += "".join(T(x0 + (i - len(z) + 1 + j + .5) * q, y, k, 23, R if i == len(A) - 1 else INK) for j, k in enumerate(z))
                st = 1
            elif st and i == len(A) - 1: s += "" 
            st = 1
    return fig(s, x0 + len(A) * q + 14, y + 12, cap, cap)


def gareu(a, cap, fig):
    s, x = "", 0
    for p in " ".join(a).split(" / "):
        v = p.split(); s += ln(x + 58, 40, x + 28, 74, GR, 3) + ln(x + 58, 40, x + 88, 74, GR, 3)
        for k, (t, cx, cy, f) in enumerate(zip(v, (58, 28, 88), (24, 86, 86), ("#ffe2a8", "#cfe6f7", "#d6efd8"))): s += ci(cx + x, cy, 20, "#fff" if t == "_" else f, INK, 2.2) + (T(cx + x, cy + 7, t, 19) if t != "_" else T(cx + x, cy + 7, "?", 19, R))
        x += 126
    return fig(s, x - 8, 112, cap, cap)


def dal(a, cap, fig):
    y, m = int(a[0]), int(a[1]); M = {int(v) for v in a[2:]}; f, n = calendar.monthrange(y, m); f = (f + 1) % 7; q = 40; rows = (f + n + 6) // 7
    s = rc(2, 2, 7 * q + 4, 30, G, INK, 2, 6) + T(7 * q / 2 + 4, 23, "%d년 %d월" % (y, m), 16, "#fff")
    for i, w in enumerate("일월화수목금토"): s += T(4 + (i + .5) * q, 52, w, 14, R if i == 0 else B if i == 6 else INK)
    for d in range(1, n + 1):
        k = d + f - 1; X, Y = 4 + k % 7 * q, 60 + k // 7 * 30
        s += (rc(X + 4, Y + 1, q - 8, 27, "#ffe2a8", O, 2, 7) if d in M else "") + T(X + q / 2, Y + 20, str(d), 15, R if k % 7 == 0 else B if k % 7 == 6 else INK)
    return fig(s, 7 * q + 8, 64 + rows * 30, cap, cap)


def muk(a, cap, fig):
    s, x = "", 6
    for p in " ".join(a).split(" / "):
        t, o = (int(v) for v in p.split("+")); 
        for i in range(t // 10): s += "".join(rc(x, 6 + j * 13, 13, 13, "#f4c95d", "#8a6a14", 1.4, 2) for j in range(10)); x += 19
        x += 8
        for j in range(o): s += rc(x + j // 5 * 19, 6 + 13 * 9 - j % 5 * 19, 13, 13, "#8fc7ef", "#235f8c", 1.4, 2)
        x += (o + 4) // 5 * 19 + 34
    return fig(s, x - 24, 144, cap, cap)


def gonggi(a, cap, fig):
    s, x, P = "", 8, ["#e4574a", "#2f9a5f", "#3b82c9", "#eab52e"]
    for t in a:
        k = 0
        for c, v in enumerate(t.split("+")):
            for _ in range(int(v)): X, Y = x + k // 2 * 27 + 12, 18 + k % 2 * 27; s += "<path d='M%g %gl9-6 9 6v9l-9 6-9-6Z' transform='translate(-9 -8)' fill='%s' stroke='%s' stroke-width='1.8' stroke-linejoin='round'/>" % (X, Y, P[c % 4], INK); k += 1
        x += (k + 1) // 2 * 27 + 34
    return fig(s, x - 24, 66, cap, cap)


FIG = {"won": won, "yut": yut, "sero": sero, "nanum": nanum, "gareu": gareu, "dal": dal, "muk": muk, "gonggi": gonggi}
WORD = {"Yes": "예", "No": "아니요", "hundreds": "백", "tens": "십", "ones": "일", "thousands": "천", "écart": "차", "Differenz": "차", "triangular prism": "삼각기둥", "half of the circumference": "원주의 절반", "impossible": "불가능하다", "unlikely": "~아닐 것 같다", "equal": "반반이다", "even chance": "반반이다", "likely": "~일 것 같다", "certain": "확실하다",
        "cube": "정육면체", "cuboid": "직육면체", "sphere": "구", "cylinder": "원기둥", "cone": "원뿔", "pyramid": "각뿔", "prism": "각기둥", "Key": "범례", "Group": "항목", "Tally": "표시", "Frequency": "합계", "hour": "시", "minute": "분"}


def tidy(h):
    h = h.replace("<span class='ct'>Output</span>", "<span class='ct'>실행 결과</span>")
    h = re.sub(r"(<p class='sn-ex-a'>)(?!답:)", r"\1답: ", h)
    h = re.sub(r"(?<=>)[^<]+", lambda m: re.sub(r"(?<=\d) (?=(?:km/h|m/s²?|[ckmn]?m[²³]?|[km]?g|m?L|t|kWh|[kM]?[JWNV]|Hz|m?A|Pa|hPa|dB|Ω|mol|K)(?![\w/]))", "\u00a0", m.group(0)), h)      # a number stays with its unit
    h = re.sub(r"(?<=>)[^<]+", lambda m: re.sub(r"(?<![\d,.] )(?<![\d,.])(\d{1,4}|\?|□)[ \u00a0]([+−×÷])[ \u00a0](\d{1,4}|\?|□)[ \u00a0]=[ \u00a0](\d{1,4}|\?|□)(?!\d)", "\\1\u00a0\\2\u00a0\\3\u00a0=\u00a0\\4", m.group(0)), h)
    def f(t):
        t = re.sub(r"(?<![\d,.])[1-9],\d{3}(?![\d,])", lambda m: m.group(0).replace(",", ""), t)
        if re.fullmatch(r"[1-9]\d{4,}", t) and not re.fullmatch(r"[01]+", t): t = "{:,}".format(int(t))
        return WORD.get(t.strip(), t)
    def svg(v):
        x = re.sub(r"(<text[^>]*>)([^<]*)", lambda m: m.group(1) + f(m.group(2)), v.group(1)); c = re.sub(r"<[^>]+>", "", v.group(2)).replace("'", "’").strip()
        return re.sub(r"aria-label='[^']*'", lambda m: "aria-label='%s'" % c if c else m.group(0), x, count=1) + "<figcaption>" + v.group(2)
    return re.sub(r"(<svg(?:(?!</svg>).)*</svg>)<figcaption>((?:(?!</figcaption>).)*)", svg, h, flags=re.S)
