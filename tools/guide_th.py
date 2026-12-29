# -*- coding: utf-8 -*-
"""
Pictures of the Thai classroom (used by guide.py). In th/ write 1,234 (comma from 1,000), 2.5, 12 ÷ 3, 17 ÷ 5 = 3 เศษ 2, 25 บาท 50 สตางค์, 8.30 น., (3, 4), “ … ”
In a long label a bar ¦ marks a place where the line may break (Thai has no spaces between words): ตั้งหลัก¦ให้ตรงกัน
  !baht 100 20 10 5 1 0.50 | c            banknotes and coins
  !tang 348 + 275 | c      ตั้งบวก ตั้งลบ ตั้งคูณ the Thai way: the sign on the right, a double line under the answer; numbers carried in red; !tang 3.40 + 2.75
  !han 96 4 | c                          long division, the answer on top
  !khit 12 | c                           spring scale of 1.5 kg marked in ขีด (12 = 1 kg 2 khit)
  !patithin 2570 5 13 14 | c             one month of the Buddhist year, Sunday first, some days marked
  !thaep มะลิ:4=36 / ต้น:4,~1.5=12 / =? | c        bar model: rows name:part,part; part = length[*equal parts][=label], ~ = dashed; last row "=label" = brace for the whole
  !lai s d s d ? | c                     woven cloth border: s = สามเหลี่ยม d = ข้าวหลามตัด o = วงกลม x = กากบาท ? = empty
  !lak ร้อย สิบ หน่วย / 3 4 5 | c          place-value table;  !mat 34 | c = bundles of ten sticks;  !luk 5+3 / 4 | c = marbles
  !rup 5 apple=ป.1:20 apple=ป.2:15 | c   pictograph;  !roi ผลไม้ รอยขีด จำนวน / มะม่วง:7 | c = tally table;  !tum นุ่น > เหล็ก | c = balance
  !tone กา ก่า:1 ก้า:2 ก๊า:3 ก๋า:4 | c   the five tones as lines (0 สามัญ 1 เอก 2 โท 3 ตรี 4 จัตวา)
  !klon oooooooo oooooooo / oooooooo oooooooo ; สดับ รับ รอง ส่ง ; 1.8-2.3 2.8-3.8 3.8-4.3 | c   verse form: o = syllable, e = ไม้เอก, t = ไม้โท, ( = สร้อย; lines join rhymes (part.word)
  !sen 0 10 3 | c = number track;  !yaek 45 / 20 ? | c = whole and parts;  !thiap มะลิ:12 ต้น:30 | c = two bars;  !jan apple 3x4 | c = plates;  !phaen 6x5 วัด:B2 A1>C1 | c = map;  !maiban 6 0 2.5 | c = ruler"""
import calendar, re
import guide_br, guide_kr, guide_in, guide_it, guide_eu, guide_id, guide_vn
from guide_ca import T as T0
from math import cos, sin, pi
INK, G, O, R, B = "#2b2b2b", "#006633", "#d98a1f", "#d9483b", "#2f7fc4"
rc, ln, circ = guide_kr.rc, guide_kr.ln, guide_id.circ
MARK = re.compile("[\u0e31\u0e34-\u0e3a\u0e47-\u0e4e]")
def T(x, y, s, *a, **k): return T0(x, y, str(s).replace("¦", ""), *a, **k)
def wid(s): return len(MARK.sub("", s.replace("¦", "")))


def baht(a, cap, fig):
    NOTE = {20: "#bfe0b4", 50: "#b5d2ee", 100: "#f1b3ac", 500: "#cdbce6", 1000: "#d9cdbf"}; COIN = {10: 25, 5: 23, 2: 21, 1: 19, .5: 18, .25: 16}; s, x, W, y = "", 4, 0, 32
    for t in a:
        v = float(t.replace(",", "")); n = v in NOTE; w = 104 if n else 2 * COIN[v]
        if x > 4 and x + w > 440: W = max(W, x); x = 4; y += 60
        if n: s += rc(x, y - 24, 104, 48, NOTE[v], INK, 2, 4) + rc(x + 5, y - 19, 94, 38, "none", "#fff", 1.4, 3) + T(x + 44, y + 3, "{:,.0f}".format(v), 18) + T(x + 44, y + 18, "บาท", 11) + "<ellipse cx='%g' cy='%g' rx='11' ry='14' fill='#fff' fill-opacity='.6'/>" % (x + 84, y)
        else:
            r = COIN[v]; s += circ(x + r, y, r, "#dcc98a" if v in (10, 2) else "#c98d5b" if v < 1 else "#cfd5da", INK, 2) + (circ(x + r, y, r - 9, "#cfd5da" if v == 10 else "none", "#7a7f83", 1.2) if v == 10 else "") + T(x + r, y + (3 if v < 1 else 5), "%g" % (v * 100 if v < 1 else v), 13 if v < 1 else 15) + (T(x + r, y + 13, "สต.", 9) if v < 1 else "")
        x += w + 8
    return fig(s, max(W, x), y + 30, cap, cap)


def tang(a, cap, fig):
    A, op, Z = a[0], a[1].replace("-", "−").replace("x", "×"), a[2]; q = 24
    d = lambda t: len(t.split(".")[1]) if "." in t else 0
    s = ""; rows = []
    if op == "×":
        n, m = int(A.replace(".", "")), int(Z.replace(".", "")); dp = d(A) + d(Z); r = str(n * m).rjust(dp + 1, "0"); L = [A, Z]
        parts = [str(n * int(z)) + " " * i for i, z in enumerate(reversed(str(m))) if int(z)] if len(str(m).rstrip("0")) > 1 else []
        res = r[:-dp] + "." + r[-dp:] if dp else r; car = []
        if not parts:
            z = int(str(m).strip("0") or 0); k = 0; e = len(str(m)) - len(str(m).rstrip("0")); dg = str(n)
            for i, c in enumerate(reversed(dg)):
                k = (int(c) * z + k) // 10
                if k and i < len(dg) - 1: car.append((i + 1, k))
    else:
        k = max(d(A), d(Z)); f = lambda t: (t if "." in t or not k else t + ".") + "0" * (k - d(t)); L = [f(A), f(Z)]; n, m = (int(x.replace(".", "")) for x in L); parts = []; v = n + m if op == "+" else n - m; r = str(v).rjust(k + 1, "0")
        res = r[:-k] + "." + r[-k:] if k else r; car = []; bor = {}
        p1, p2 = str(n), str(m).rjust(len(str(n)), "0"); p1 = p1.rjust(len(p2), "0"); c = 0
        if op == "+":
            for i in range(len(p1)):
                c = (int(p1[-1 - i]) + int(p2[-1 - i]) + c) // 10
                if c and i < len(p1) - 1: car.append((i + 1, c))
        else:
            D = [int(x) for x in reversed(p1)]; E = [int(x) for x in reversed(p2)]
            for i in range(len(D)):
                if D[i] < E[i]:
                    j = i + 1
                    while D[j] == 0: D[j] = 9; bor[j] = 9; j += 1
                    D[j] -= 1; bor[j] = D[j]; D[i] += 10; bor[i] = D[i]
    al = [x.replace(".", "") if op != "×" else x for x in L]; dp = d(L[0]) if op != "×" else 0
    N = max(len(x.replace(".", "")) for x in L + [res] + [p.rstrip() + " " * 0 for p in parts]); X = lambda i: 14 + q * (N - i) - q / 2; y = 26 if not (car or op == "−" and bor) else 42
    def put(t, y, c=INK):
        i, o = 0, ""
        for z in reversed(t):
            if z == ".": o += T(X(i) + q / 2, y, ".", 24, c); continue
            if z != " ": o += T(X(i), y, z, 23, c)
            i += 1
        return o
    s += "".join(T(X(i), y - 24, k, 14, R) for i, k in car)
    if op == "−" and bor: s += "".join(T(X(i), y - 24, k, 14, R) + ln(X(i) - 8, y + 2, X(i) + 8, y - 16, R, 1.8) for i, k in bor.items())
    s += put(L[0], y) + put(L[1], y + 30) + T(X(0) + q + 6, y + 16, op, 23, B); w = X(0) + q / 2 + 2; y += 40; s += ln(10, y, w, y, INK, 2.2)
    for i, p in enumerate(parts): s += put(p, y + 26, "#555"); y += 28; s += T(X(0) + q + 6, y, "+", 20, B) if i == len(parts) - 1 else ""
    if parts: y += 8; s += ln(10, y, w, y, INK, 2.2)
    s += put(res, y + 27, G) + ln(10, y + 37, w, y + 37, INK, 2) + ln(10, y + 42, w, y + 42, INK, 2)
    return fig(s, w + q + 16, y + 50, cap, cap)


def khit(a, cap, fig):
    k = float(a[0]); cx, cy = 130, 122; P = lambda v, r: (cx + r * sin(2 * pi * v / 15), cy - r * cos(2 * pi * v / 15))
    s = "<path d='M70 212L84 190H176L190 212Z' fill='#9aa7ad' stroke='%s' stroke-width='2'/>" % INK + circ(cx, cy, 88, "#d8dee2", INK, 2.4) + circ(cx, cy, 79, "#fff", INK, 1.8)
    for i in range(30): v = i / 2; s += ln(*P(v, 78), *P(v, 66 if i % 2 == 0 else 71), INK, 2.2 if i % 2 == 0 else 1.2)
    for v, t, dx in ((0, "0", 0), (5, "½ กก.", 24), (10, "1 กก.", -22)): x, y = P(v, 98); s += T(x + dx, y + 6, t, 15)
    s += T(cx, cy + (34 if k < 4 or k > 11 else -26), "ช่องใหญ่ละ 1 ขีด", 11, "#555")
    return fig(s + ln(cx, cy, *P(k, 60), R, 4.5) + circ(cx, cy, 6, R, R, 1), 260, 218, cap, cap)


MON = "มกราคม กุมภาพันธ์ มีนาคม เมษายน พฤษภาคม มิถุนายน กรกฎาคม สิงหาคม กันยายน ตุลาคม พฤศจิกายน ธันวาคม".split()
def patithin(a, cap, fig):
    be, m = int(a[0]), int(a[1]); mark = {int(z) for z in a[2:]}; off = (calendar.weekday(be - 543, m, 1) + 1) % 7; n = calendar.monthrange(be - 543, m)[1]; q = 40
    s = rc(2, 2, 7 * q + 8, 30, "#2f6f52", INK, 2, 5) + T(3.5 * q + 6, 23, "%s พ.ศ. %d" % (MON[m - 1], be), 16, "#fff"); r = 0
    for i, w in enumerate("อา. จ. อ. พ. พฤ. ศ. ส.".split()): s += T(6 + (i + .5) * q, 50, w, 13, R if i == 0 else INK)
    for d in range(1, n + 1):
        c = (d + off - 1) % 7; r = (d + off - 1) // 7; x, y = 6 + (c + .5) * q, 74 + r * 27
        if d in mark: s += rc(x - 16, y - 17, 32, 24, "#f6d58a", O, 1.8, 6)
        s += T(x, y, str(d), 14.5, R if c == 0 else INK)
    return fig(s, 7 * q + 12, 88 + r * 27, cap, cap)


def lai(a, cap, fig):
    q, s = 44, ""
    for i, c in enumerate(a):
        x = 3 + q * i; m = x + q / 2; s += rc(x, 3, q, 48, {"s": "#f4e3c1", "d": "#dfeee4", "o": "#dfe8f5", "x": "#f6dcd6", "?": "#fff"}[c], INK, 2)
        s += {"s": "<path d='M%g 12L%g 43H%gZ' fill='#c8452f' stroke='%s' stroke-width='1.6'/>" % (m, m + 17, m - 17, INK), "d": "<path d='M%g 8L%g 27L%g 46L%g 27Z' fill='#2f8f57' stroke='%s' stroke-width='1.6'/>" % (m, m + 15, m, m - 15, INK), "o": circ(m, 27, 14, "#2f7fc4", INK, 1.6), "x": ln(m - 12, 15, m + 12, 39, "#7c5cc4", 6) + ln(m + 12, 15, m - 12, 39, "#7c5cc4", 6), "?": T(m, 36, "?", 26, R)}[c]
    return fig(s, q * len(a) + 6, 54, cap, cap)


def rup(a, cap, fig):
    import guide_sci
    k = int(a[0]) if a[0].isdigit() else 1; Q = [x.split("=", 1) for x in (a[1:] if a[0].isdigit() else a)]; s, W = "", 0; x0 = 18 + 9 * max(wid(z.rsplit(":", 1)[0]) for _, z in Q)
    for r, (ic, z) in enumerate(Q):
        n, v = z.rsplit(":", 1); v = float(v) / k; y = 24 + 46 * r; s += T(4, y + 5, n.replace("_", " "), 15, INK, a="start")
        for i in range(int(v)): s += guide_sci.icon(ic, x0 + 20 + 38 * i, y, .38)
        if v % 1: s += "<svg x='%g' y='%g' width='19' height='38' viewBox='0 0 19 38'>%s</svg>" % (x0 + 1 + 38 * int(v), y - 19, guide_sci.icon(ic, 19, 19, .38))
        s += ln(4, y + 22, x0 + 38 * max(1, -int(-v // 1)), y + 22, "#cfd8d2", 1.4); W = max(W, x0 + 38 * -int(-v // 1))
    return fig(s, W + 6, 46 * len(Q) + 4, cap, cap)


def thaep(a, cap, fig):
    return guide_vn.sodo(re.sub(r"(?<=\d),(?=\d{3}(?![\d=*.]))", "‚", " ".join(a)).split(), cap, fig).replace("‚", ",")


def tone(a, cap, fig):
    N = "สามัญ เอก โท ตรี จัตวา".split(); C = [G, B, O, "#6a3fa0", R]; s = ""; w = 66
    P = ["M0 26Q24 27 42 31", "M0 38Q20 45 42 48", "M0 13C12 6 22 14 42 46", "M0 20Q24 19 42 5", "M0 38C10 56 24 48 42 8"]
    for i, t in enumerate(a):
        k = int(t.split(":")[1]) if ":" in t else 0; x = 4 + i * (w + 4)
        s += rc(x, 4, w, 62, "#f8fbf7", "#b9c7bd", 1.2, 6) + "".join(ln(x + 6, y, x + w - 6, y, "#e1e8e2", 1) for y in (18, 34, 50))
        s += "<path transform='translate(%d 7)' d='%s' fill='none' stroke='%s' stroke-width='4' stroke-linecap='round'/>" % (x + 12, P[k], C[k]) + T(x + w / 2, 87, t.split(":")[0].replace("_", " "), 17, C[k]) + T(x + w / 2, 105, "เสียง" + N[k], 10.5)
    return fig(s, 4 + len(a) * (w + 4), 112, cap, cap)


def klon(a, cap, fig):
    form, lab, rh = [z.split() for z in " ".join(a).split(";")]; rows, cur = [], []
    for z in form + ["/"]:
        if z == "/": rows.append(cur); cur = []
        else: cur.append(z)
    D, s, pos, y, k, W = 19.5, "", {}, 40, 0, 0
    gx = max(len(r[0]) for r in rows) * D + 26
    for r in rows:
        for j, part in enumerate(r):
            k += 1; x = 12 + j * gx
            if k <= len(lab) and lab[k - 1] != "-": s += T(x + len(part) * D / 2 - D / 2, y - 21, lab[k - 1].replace("_", " "), 11, G)
            for i, c in enumerate(part):
                pos[k, i + 1] = (x + i * D, y); s += circ(x + i * D, y, 6.8, "#fff" if c == "(" else {"e": "#cfe3f5", "t": "#fbdcae"}.get(c, "#e9f2ea"), "#9aa5a0" if c == "(" else INK, 1.4)
                if c in "et": s += "<path d='%s' fill='none' stroke='%s' stroke-width='2' stroke-linecap='round'/>" % ("M%.1f %.1fv-6" % (x + i * D, y - 10) if c == "e" else "M%.1f %.1fq-3 -1 -1 -4q3 1 1.500 4q3 -1 4 -5" % (x + i * D - 1, y - 10), B if c == "e" else O)
            W = max(W, x + len(part) * D)
        y += 62
    for n, z in enumerate(rh):
        c = [R, B, O, "#6a3fa0"][n % 4]; (x1, y1), (x2, y2) = [pos[tuple(map(int, q.split(".")))] for q in z.split("-")]
        if y1 == y2: d = "M%.1f %.1fV%.1fH%.1fV%.1f" % (x1, y1 + 8, y1 + 15 + n % 2 * 5, x2, y2 + 8)
        elif y2 - y1 > 70 and x1 != x2: g = gx + 12 - D / 2 - 15 - n % 2 * 5; d = "M%.1f %.1fV%.1fH%.1fV%.1fH%.1fV%.1f" % (x1, y1 + 8, y1 + 15 + n % 3 * 5, g, y2 - 20, x2, y2 - 8)
        else: d = "M%.1f %.1fV%.1fH%.1fV%.1f" % (x1, y1 + 8, y1 + 15 + n % 3 * 5, x2, y2 - 8)
        s += "<path d='%s' fill='none' stroke='%s' stroke-width='2.2' stroke-linejoin='round'/>" % (d, c) + "".join(circ(px, py, 6.8, c, INK, 1.2) for px, py in ((x1, y1), (x2, y2)))
    return fig(s, W + 4, y - 30, cap, cap)


FIG = {"tone": tone, "klon": klon, "baht": baht, "tang": tang, "han": guide_kr.nanum, "khit": khit, "patithin": patithin, "thaep": thaep, "lai": lai, "lak": guide_vn.hang, "mat": guide_in.FIG["tilli"], "luk": guide_id.kelereng, "rup": rup, "roi": guide_eu.strich, "tum": guide_id.timbang,
       "sen": guide_br.FIG["linha"], "yaek": guide_br.FIG["barrinhas"], "thiap": guide_br.FIG["lado"], "jan": guide_it.FIG["piatti"], "phaen": guide_id.peta, "maiban": guide_vn.thuoc}
WORD = {"Yes": "ใช่", "No": "ไม่ใช่", "hundreds": "ร้อย", "tens": "สิบ", "ones": "หน่วย", "thousands": "พัน", "écart": "ผลต่าง", "diferença": "ผลต่าง", "Differenz": "ผลต่าง", "differenza": "ผลต่าง", "diferencia": "ผลต่าง", "selisih": "ผลต่าง",
        "triangular prism": "ปริซึมสามเหลี่ยม", "half of the circumference": "ครึ่งหนึ่งของเส้นรอบวง", "impossible": "ไม่เกิดขึ้น", "unlikely": "โอกาสน้อย", "equal": "เท่า ๆ กัน", "even chance": "เท่า ๆ กัน", "likely": "โอกาสมาก", "certain": "แน่นอน",
        "cube": "ลูกบาศก์", "cuboid": "ทรงสี่เหลี่ยมมุมฉาก", "sphere": "ทรงกลม", "cylinder": "ทรงกระบอก", "cone": "กรวย", "pyramid": "พีระมิด", "prism": "ปริซึม", "Key": "คำอธิบาย", "Group": "กลุ่ม", "Tally": "รอยขีด", "Frequency": "ความถี่", "hour": "ชั่วโมง", "minute": "นาที"}


UNIT = {"กิโลเมตร": "km", "กม.": "km", "เซนติเมตร": "cm", "ซม.": "cm", "มิลลิเมตร": "mm", "มม.": "mm", "เมตร": "m", "ม.": "m", "กิโลกรัม": "kg", "กก.": "kg", "กรัม": "g", "ก.": "g", "ตัน": "t", "มิลลิลิตร": "ml", "มล.": "ml", "ลิตร": "l", "บาท": "€", "สตางค์": "ct", "ชั่วโมง": "h", "ชม.": "h", "วินาที": "s", "นาที": "min"}
UN = re.compile(r"(?<=\d )(?:%s)(?![ก-๛])" % "|".join(re.escape(k) for k in sorted(UNIT, key=len, reverse=True)))


def join(src):
    """17 ÷ 5 = 3 เศษ 2 -> R 2; units and Thai words apart from the numbers, so that the sums can be checked"""
    def j(x):
        x = re.sub(r"(?<=\d) เศษ (?=\d)", " R ", x); x = re.sub(r"(?<=\d)(?=[ก-๛])", " ", re.sub(r"(?<=\d),(?=\d{3})", "", x))
        x = UN.sub(lambda m: UNIT[m[0]], x)
        x = re.sub(r"[\d.+−×÷=() a-zขีด]+", lambda r: re.sub(r"(\d+(?:\.\d+)?) ขีด", lambda m: "%g g" % (float(m[1]) * 100) if re.search(r"\d k?g\b", r[0]) else m[1], r[0]), x); x = guide_eu._units(x)
        x = re.sub(r"(?<=\d) %", "%", re.sub(r"\b(?:sin|cos|tan|log|ln)[ (]\d[\d.]*[°)]*", "x", re.sub(r"[A-Za-z][′″]\([^()]*\)", "x", x)))
        return re.sub(r"(?<=\d) ?(?:min|h|s|t|ml|l|ct|€|ขีด|บาท|สตางค์|ตร\.?ซม\.|ตร\.?ม\.|ลบ\.?ซม\.|ซม\.|กม\.|มม\.|ม\.|กก\.|ก\.|มล\.|ล\.|กรัม|กิโลกรัม|ลิตร|เมตร|เซนติเมตร|km|cm|mm|m|kg|g|°)(?![\w²³/])", "", x)
    return "\n".join(l[:l.index("|")] + j(l[l.index("|"):]) if l[:1] == "!" and "|" in l else l if l[:1] == "!" else j(l) for l in src.split("\n"))


def tidy(h):
    h = h.replace("<span class='ct'>Output</span>", "<span class='ct'>ผลลัพธ์</span>").replace("¦", "")
    h = re.sub(r"(<p class='sn-ex-a'>)(?!ตอบ)", r"\1ตอบ: ", h)
    h = re.sub(r"(?<=>)[^<]+", lambda m: re.sub(r"(?<=\d) (?=(?:km/h|m/s²?|[ckmn]?m[²³]?|[km]?g|m?L|kWh|[kM]?[JWNV]|Hz|m?A|Pa|dB|Ω|mol|K)(?![\w/])|บาท|สตางค์|(?:ซม|กม|มม|ม|กก|ก|มล|ล|น)\.)", "\u00a0", m.group(0)), h)
    h = re.sub(r"(?<=>)[^<]+", lambda m: re.sub(r"(?<![\d,.] )(?<![\d,.])(\d{1,4}|\?|▢)[ \u00a0]([+−×÷])[ \u00a0](\d{1,4}|\?|▢)[ \u00a0]=[ \u00a0](\d{1,4}|\?|▢)(?!\d)", "\\1\u00a0\\2\u00a0\\3\u00a0=\u00a0\\4", m.group(0)), h)
    px = [False]
    def f(t):
        if re.fullmatch(r"[+−]?\d{4,}", t) and not px[0] and not re.fullmatch(r"[01]+", t.strip("+−").replace("1000", "2")) and not 1400 < int(t.strip("+−")) < 2700: t = (t[0] if t[0] in "+−" else "") + "{:,}".format(int(t.strip("+−")))
        t = re.sub(r"^(\d{1,2}):(\d\d)$", r"\1.\2", t); t = re.sub(r"^฿?(\d+)$", r"\1", t)
        return WORD.get(t.strip(), t)
    def svg(v):
        px[0] = "picture made of pixels" in v.group(1)
        x = re.sub(r"(<text[^>]*>)([^<]*)", lambda m: m.group(1) + f(m.group(2)), v.group(1)); c = re.sub(r"<[^>]+>", "", v.group(2)).replace("'", "’").strip()
        return re.sub(r"aria-label='[^']*'", lambda m: "aria-label='%s'" % c if c else m.group(0), x, count=1) + "<figcaption>" + v.group(2)
    return re.sub(r"(<svg(?:(?!</svg>).)*</svg>)<figcaption>((?:(?!</figcaption>).)*)", svg, h, flags=re.S)
