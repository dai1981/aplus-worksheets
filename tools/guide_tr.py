# -*- coding: utf-8 -*-
"""
Pictures of the Turkish classroom (used by guide.py). In tr/ write 4.536, 12.345, 2,5, 12 ÷ 3, %25, 25 TL, 50 kuruş, 08.30, (3, 4), “ … ”; no suffix straight after a number that changes
  !tl 100 20 5 1 50kr 25kr | c       banknotes (5–200) in the first rows, coins (1 TL and kuruş) below
  !alta 367 + 258 / 52 - 18 / 34 x 26 / 3,5 + 1,25 | c     alt alta işlem: Y O B on top, eldeler in circles, the broken onluk crossed out
  !bolme 87 5 | c                    long division with the divisor on the right;   !bolme 87 5 2 = two decimals
  !basamak binler yüzler onlar birler / 4 5 3 6 | c       place-value table
  !okey 5k 6k 7k ? | c               number tiles 1–13: k red, m blue, s yellow, y black, ? = hidden
  !kilim g k g k ? | c               a strip of kilim motifs: g göz, k koçboynuzu, y yıldız, s suyolu, t tarak, ? = empty
  !takvim 3/2027 23 | c              calendar page, pazartesi first, days marked
  !cubuk 47 | c                      bundles of ten sticks and single ones
  !cetele Ad Çetele Sayı / Elma:7 Armut:4 | c = tally table;  !nesne 1 apple=Elma:4 star=…:3 | c = object graph;  !nokta 3 4 4 5 5 5 7 | c = dot plot
  !tabak star 3x4 | c = equal groups;  !serit 45 / 20 ? | c = whole and parts;  !fark Elif:8 Can:13 | c = two bars;  !yol 0 20 7 | c = boxes from 0 to 20
  !terazi taş > pamuk | c;  !kroki 6x5 Okul:B2 A1>C1>C3 | c = map with a path;  !merdiven km m cm mm km>m | c = ladder of units"""
import calendar, re
import guide_fr as F, guide_es as S, guide_it as I, guide_id as D
from guide_ca import T
INK, R, B, G, O = F.INK, F.R, F.B, F.G, F.O
rc, ln = F.rc, F.ln
NOTE = {5: "#d5c3dd", 10: "#eeb0a4", 20: "#bfdcae", 50: "#f1c98c", 100: "#aecbe8", 200: "#e8b7cf"}


def tl(a, cap, fig):
    N = [int(t) for t in a if t.isdigit() and int(t) >= 5]; C = [t for t in a if t not in map(str, N)]; s = ""; per = 4; w = 88
    for i, v in enumerate(N):
        x, y = 4 + i % per * (w + 6), 4 + i // per * 50
        s += rc(x, y, w, 42, NOTE[v], INK, 1.8, 4) + rc(x + 5, y + 5, w - 10, 32, "none", "#fff", 1.4, 3) + "<circle cx='%g' cy='%g' r='9' fill='#fff' fill-opacity='.6'/>" % (x + w - 18, y + 21) + T(x + w / 2 - 6, y + 27, "%d TL" % v, 17, INK)
    y = 4 + -(-len(N) // per) * 50; x = 4
    for t in C:
        k = "kr" in t; v = int(t.replace("kr", "")); r = {5: 13, 10: 14.5, 25: 16, 50: 18, 1: 20}[v]
        if x + 2 * r > 380: x = 4; y += 46
        s += "<circle cx='%g' cy='%g' r='%g' fill='%s' stroke='%s' stroke-width='2'/>" % (x + r, y + 21, r, "#e3c56d" if k else "#d9dde0", INK) + ("" if k else "<circle cx='%g' cy='%g' r='14' fill='#e3c56d' stroke='%s' stroke-width='1'/>" % (x + r, y + 21, INK)) + T(x + r, y + (25 if not k or v > 9 else 25), str(v) if k else "1 TL", 12.5 if k else 10.5, INK) + (T(x + r, y + 21 + r + 11, "kr", 10.5, INK) if k else ""); x += 2 * r + 8
    return fig(s, min(max(min(len(N), per) * (w + 6), x if y < 5 + -(-len(N) // per) * 50 else 380, 90) + 4, 388), y + (54 if C else 0), cap, cap)


def alta(a, cap, fig):
    s = F.posee(a + (["cassage"] if "-" in a else []), cap, fig); s = re.sub(r">([ucd])</text>", lambda m: ">%s</text>" % {"c": "Y", "d": "O", "u": "B"}[m[1]], s)
    return s


COL = ["#fbd9d1", "#cfe0f4", "#cfe9d6", "#fbe6b0", "#d9c9ee", "#ead9c4", "#d3e6e6"]
def basamak(a, cap, fig):
    L = [r.split() for r in " ".join(a).split(" / ")]; n = max(map(len, L)); w = max(48, min(86, max(len(t) for t in L[0]) * 8 + 10)); s = ""
    for r, row in enumerate(L):
        for i, t in enumerate(row):
            s += rc(4 + i * w, 4 + r * 34, w, 34, COL[(n - 1 - i) % 7] if r == 0 else "#fff", INK, 1.8) + T(4 + i * w + w / 2, 26 + r * 34 + (2 if r else 0), "" if t == "_" else t.replace("_", " "), 18 if r else 13.5, INK)
    return fig(s, 8 + n * w, 8 + len(L) * 34, cap, cap)


def okey(a, cap, fig):
    C = {"k": R, "m": B, "s": "#d99a00", "y": "#222"}; s = ""
    for i, t in enumerate(a):
        x = 4 + i % 9 * 40; y = 4 + i // 9 * 62; m = re.fullmatch(r"(\d+)([kmsy]?)", t); c = C[(m and m[2]) or "y"]
        s += rc(x, y, 34, 52, "#fdf3da", INK, 1.8, 6) + (T(x + 17, y + 27, m[1], 20, c) + "<circle cx='%g' cy='%g' r='4.5' fill='none' stroke='%s' stroke-width='2.4'/>" % (x + 17, y + 39, c) if m else T(x + 17, y + 34, "?", 22, O))
    return fig(s, min(len(a), 9) * 40 + 4, 60 + (len(a) - 1) // 9 * 62, cap, cap)


def kilim(a, cap, fig):
    w = 50; n = len(a); s = rc(3, 3, n * w + 10, w + 26, "#a8322a", INK, 2) + "".join("<path d='M%g 3v-3M%g %gv3' stroke='%s'/>" % (8 + i * 7, 8 + i * 7, w + 29, INK) for i in range((n * w) // 7)); P = lambda d, f, k="none": "<path d='%s' fill='%s' stroke='%s' stroke-width='2.2' stroke-linejoin='round'/>" % (d, f, k)
    for i, t in enumerate(a):
        x, y = 8 + i * w, 16; s += rc(x, y, w, w, ["#f4e7c8", "#efdcb2"][i % 2], "#7a2620", 1.4); X, Y = x + w / 2, y + w / 2
        if t == "g": s += P("M%g %gl19 19-19 19-19-19z" % (X, Y - 19), "#2f6fb4", INK) + P("M%g %gl9 9-9 9-9-9z" % (X, Y - 9), "#fff", INK) + "<circle cx='%g' cy='%g' r='3.4' fill='%s'/>" % (X, Y, INK)
        elif t == "k": s += "<path d='M%g %gV%gM%g %gC%g %g %g %g %g %gq2 7 8 5M%g %gC%g %g %g %g %g %gq-2 7 -8 5' fill='none' stroke='#b5342a' stroke-width='5' stroke-linecap='round'/>" % (X, Y + 19, Y - 8, X, Y - 8, X - 4, Y - 20, X - 21, Y - 18, X - 19, Y - 4, X, Y - 8, X + 4, Y - 20, X + 21, Y - 18, X + 19, Y - 4)
        elif t == "y": s += rc(X - 13, Y - 13, 26, 26, "#d99a1a", INK, 2) + P("M%g %gl18.5 18.5-18.5 18.5-18.5-18.5z" % (X, Y - 18.5), "#d99a1a", INK) + rc(X - 5, Y - 5, 10, 10, "#fff", INK, 1.6)
        elif t == "s": s += "<path d='M%g %gl10-14 10 14 10-14 10 14M%g %gl10-14 10 14 10-14 10 14' fill='none' stroke='#2f8f57' stroke-width='4.5' stroke-linejoin='round'/>" % (X - 20, Y - 1, X - 20, Y + 15)
        elif t == "t": s += "<path d='M%g %gh32%s' fill='none' stroke='#6b4a8f' stroke-width='4.5' stroke-linecap='round'/>" % (X - 16, Y - 12, "".join("M%g %gv24" % (X - 16 + 8 * j, Y - 12) for j in range(5)))
        else: s += T(X, Y + 9, "?", 26, O)
    return fig(s, n * w + 16, w + 32, cap, cap)


AY = "Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık".split()
def takvim(a, cap, fig):
    m, y = map(int, a[0].split("/")); M = {int(t) for t in a[1:]}; w = 46; s = rc(4, 4, 7 * w, 28, R, INK, 1.6) + T(4 + 3.5 * w, 24, "%s %d" % (AY[m - 1], y), 16, "#fff")
    s += "".join(rc(4 + i * w, 32, w, 24, "#f4e7c8", INK, 1.2) + T(4 + i * w + w / 2, 49, d, 12.5, R if i > 4 else INK) for i, d in enumerate("Pzt Sal Çar Per Cum Cmt Paz".split())); W = calendar.Calendar(0).monthdayscalendar(y, m)
    for r, wk in enumerate(W):
        for i, d in enumerate(wk): s += rc(4 + i * w, 56 + r * 28, w, 28, "#ffd98a" if d in M else "#fff" if d else "#f1efe9", INK, 1.2) + (T(4 + i * w + w / 2, 76 + r * 28, str(d), 15, R if i > 4 and d not in M else INK) if d else "")
    return fig(s, 8 + 7 * w, 60 + 28 * len(W), cap, cap)


def nokta(a, cap, fig):
    V = [int(t) for t in a]; lo, hi = min(V), max(V); w = min(44, 340 / (hi - lo + 1)); m = max(V.count(v) for v in V); H = m * 20 + 10
    s = ln(6, H, 6 + w * (hi - lo + 1), H) + "".join(ln(6 + w * (v - lo + .5), H, 6 + w * (v - lo + .5), H + 6) + T(6 + w * (v - lo + .5), H + 23, str(v), 15, INK) + "".join("<circle cx='%g' cy='%g' r='7.5' fill='%s' stroke='%s' stroke-width='1.5'/>" % (6 + w * (v - lo + .5), H - 12 - 20 * k, B, INK) for k in range(V.count(v))) for v in range(lo, hi + 1))
    return fig(s, w * (hi - lo + 1) + 12, H + 30, cap, cap)


FIG = {"tl": tl, "alta": alta, "bolme": F.potence, "basamak": basamak, "okey": okey, "kilim": kilim, "takvim": takvim, "nokta": nokta, "cubuk": F.graine, "cetele": D.FIG["turus"], "nesne": D.FIG["gambar"], "tabak": I.piatti,
       "serit": F.barres, "fark": S.compara, "yol": S.tramos, "terazi": D.FIG["timbang"], "kroki": D.FIG["peta"], "merdiven": S.escalera}
WORD = {"impossible": "imkânsız", "unlikely": "az olası", "equal": "eşit", "likely": "çok olası", "certain": "kesin", "Yes": "Evet", "No": "Hayır", "AND": "VE", "OR": "VEYA", "NOT": "DEĞİL", "hundreds": "Y", "tens": "O", "ones": "B", "thousands": "Bin", "écart": "fark", "¿?": "fark", "selisih": "fark", "triangular prism": "üçgen prizma", "half of the circumference": "çevrenin yarısı", "impossible": "imkânsız", "unlikely": "az olası", "equal": "eşit olasılık", "likely": "çok olası", "certain": "kesin",
        "cube": "küp", "cuboid": "dikdörtgen prizma", "sphere": "küre", "cylinder": "silindir", "cone": "koni", "pyramid": "piramit", "prism": "prizma", "Key": "Anahtar", "Group": "Grup", "Tally": "Çetele", "Frequency": "Sıklık", "hour": "saat", "minute": "dakika"}
