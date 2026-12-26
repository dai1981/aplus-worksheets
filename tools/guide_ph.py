# -*- coding: utf-8 -*-
"""
Pictures from Philippine classrooms for the guides (used by guide.py). In ph/ write 1,000 and 45,307, ₱12.50, US spelling, metric units:
  !piso 100b 50b 20 10 5 1 25c | c          Philippine money: b = bill (20 50 100 200 500 1000), c = 25 centavos, else a peso coin (1 5 10 20)
  !hanay mangga 7 / puto 5-2 / bangka 3+4 | c   rows of things; - = crossed out, + = a gap between the groups
  !bilao puto 3x4 | c                       equal groups: 3 round bilao trays with 4 each
  !jeep 9/16 | c   !jeep 6+5 | c            the two long seats of a jeepney from above: 9 of 16 taken, or 6 and 5 in two colors
  !banig r y g r y ? | c                    a strip of a woven mat (r red, y yellow, g green, b blue, p purple, w white, o orange), ? = which one?
  !sungka 7 5 0 3 | c                       houses of a sungka board with that many shells (up to 10 in one house)
  !tala mangga=Mango:7 saging=Banana:4 | c      table with tally marks and numbers
  !larawan mangga=Mango:7 saging=Banana:4 | c   pictograph, one picture = 1
  things: mangga saging puto pandesal isda itlog bangka jeep tsinelas walis shell bata bulaklak parol bote kalabaw lapis"""
import re
INK, RD, GN, BL, YL = "#2b2b2b", "#c8323c", "#2f8f57", "#2f74b8", "#f0b02e"
S = "stroke='%s' stroke-width='1.8' stroke-linejoin='round' stroke-linecap='round'" % INK


def T(x, y, s, size=16, col=INK, a="middle"):
    return "<text x='%.1f' y='%.1f' text-anchor='%s' font-size='%s' font-weight='700' fill='%s'>%s</text>" % (x, y, a, size, col, s)


PIC = {   # 40 x 40
 "mangga": "<path d='M10 12Q22 2 32 14Q40 28 26 35Q10 39 5 27Q3 18 10 12Z' fill='#f7c437' {s}/><path d='M13 11L11 4' fill='none' {s}/><path d='M12 7Q20 1 27 5Q20 10 12 7Z' fill='#5f9e4c' {s}/><path d='M27 15Q32 21 30 27' fill='none' stroke='#fff' stroke-width='2.4' stroke-linecap='round'/>",
 "saging": "<path d='M8 5Q6 27 30 33L36 30Q18 24 14 5Z' fill='#f6da4b' {s}/><path d='M8 5L9 2H13L14 5Z' fill='#7a5a24' {s}/>",
 "puto": "<path d='M7 20L11 34H29L33 20Z' fill='#fff' {s}/><path d='M5 20Q6 8 20 8Q34 8 35 20Z' fill='#fdf3dc' {s}/><path d='M15 13H25V17H15Z' fill='#f0a23a' {s}/>",
 "pandesal": "<ellipse cx='20' cy='22' rx='16' ry='12' fill='#d99a50' {s}/><path d='M8 20Q20 13 32 20' fill='none' stroke='#8a5626' stroke-width='2'/><g fill='#f8e3b8'><circle cx='14' cy='25' r='1.2'/><circle cx='20' cy='28' r='1.2'/><circle cx='27' cy='25' r='1.2'/><circle cx='20' cy='22' r='1.2'/></g>",
 "isda": "<path d='M4 20Q14 7 28 18L37 10V30L28 22Q14 33 4 20Z' fill='#8fb8d6' {s}/><circle cx='11' cy='18' r='1.8'/><path d='M17 13Q21 20 17 27' fill='none' {s}/>",
 "itlog": "<path d='M20 4C28 4 33 17 33 24A13 13 0 0 1 7 24C7 17 12 4 20 4Z' fill='#f7e6cf' {s}/>",
 "bangka": "<path d='M3 24Q20 32 37 22L33 32Q20 38 8 32Z' fill='#c0763a' {s}/><path d='M20 27V4L33 22H20' fill='#fff' {s}/><path d='M6 37H34' stroke='#8a5a32' stroke-width='2.4'/>",
 "jeep": "<path d='M2 29V12H28L30 19L38 21V29Z' fill='#d8dde1' {s}/><path d='M2 8H29V12H2Z' fill='#c8323c' {s}/><path d='M5 14H26V19H5Z' fill='#cfe5f3' {s}/><path d='M2 23H38' stroke='#f0b02e' stroke-width='3'/><circle cx='10' cy='30' r='5' fill='#555' {s}/><circle cx='31' cy='30' r='5' fill='#555' {s}/>",
 "tsinelas": "<path d='M20 3Q32 4 30 18Q28 24 29 30Q28 38 20 38Q12 38 11 30Q12 24 10 18Q8 4 20 3Z' fill='#4f9fd0' {s}/><path d='M20 11L12 22M20 11L28 22' fill='none' stroke='#fff' stroke-width='3.4' stroke-linecap='round'/>",
 "walis": "<path d='M26 3L20 18' stroke='#8a5a32' stroke-width='4' stroke-linecap='round'/><path d='M15 17L25 20L24 37H5Z' fill='#e2bf62' {s}/><path d='M17 22L11 36M20 22L17 36' stroke='#a9803a' stroke-width='1.2'/>",
 "shell": "<path d='M20 35L5 18Q8 5 20 5Q32 5 35 18Z' fill='#f4c9b4' {s}/><path d='M20 34L12 9M20 34V6M20 34L28 9' fill='none' stroke='#b9776a' stroke-width='1.6'/>",
 "bata": "<path d='M9 38Q8 23 20 23Q32 23 31 38Z' fill='#e0663f' {s}/><circle cx='20' cy='14' r='9' fill='#c98f62' {s}/><path d='M11 13Q11 4 20 4Q29 4 29 13Q20 8 11 13Z' fill='#1f1a18'/><circle cx='17' cy='15' r='1.2'/><circle cx='23' cy='15' r='1.2'/><path d='M17 19Q20 21 23 19' fill='none' stroke='#2b2b2b' stroke-width='1.3'/>",
 "bulaklak": "<path d='M20 38V24' stroke='#4f8f45' stroke-width='3'/><g fill='#fff' {s}><ellipse cx='20' cy='8' rx='5' ry='7'/><ellipse cx='9' cy='15' rx='7' ry='5'/><ellipse cx='31' cy='15' rx='7' ry='5'/><ellipse cx='13' cy='25' rx='6' ry='5'/><ellipse cx='27' cy='25' rx='6' ry='5'/></g><circle cx='20' cy='17' r='4.4' fill='#f7cb3b' {s}/>",
 "parol": "<circle cx='20' cy='18' r='15' fill='none' stroke='#e0663f' stroke-width='2.4'/><path d='M20 4L24 14L34 14L26 20L29 30L20 24L11 30L14 20L6 14L16 14Z' fill='#f7cb3b' {s}/><path d='M12 31L9 39M28 31L31 39' stroke='#c8323c' stroke-width='3' stroke-linecap='round'/>",
 "bote": "<path d='M16 3H24V11Q30 15 30 21V37H10V21Q10 15 16 11Z' fill='#cfe9f4' {s}/><path d='M10 24H30V37H10Z' fill='#6bb3da' {s}/><path d='M15 2H25V6H15Z' fill='#2f74b8' {s}/>",
 "kalabaw": "<ellipse cx='17' cy='21' rx='13' ry='9' fill='#7d7f86' {s}/><ellipse cx='32' cy='17' rx='6' ry='6' fill='#7d7f86' {s}/><path d='M28 12Q20 8 22 3M35 12Q41 8 38 3' fill='none' stroke='#3b3b3b' stroke-width='3' stroke-linecap='round'/><path d='M8 28V37M14 29V37M21 29V37M26 27V37' stroke='#5b5d63' stroke-width='3.4'/><circle cx='34' cy='16' r='1.2'/>",
 "lapis": "<path d='M4 36L7 27L29 5L36 12L14 34Z' fill='#f4c430' {s}/><path d='M4 36L7 27L14 34Z' fill='#f3dcb4' {s}/><path d='M26 8L33 15L36 12L29 5Z' fill='#e58aa0' {s}/>",
}
PIC = {k: v.replace("{s}", S) for k, v in PIC.items()}
NAME = {"mangga": ("mango", "mangoes"), "saging": ("banana", "bananas"), "puto": ("puto", "puto"), "pandesal": ("pandesal", "pandesal"), "isda": ("fish", "fish"), "itlog": ("egg", "eggs"), "bangka": ("boat", "boats"), "jeep": ("jeepney", "jeepneys"),
        "tsinelas": ("slipper", "slippers"), "walis": ("broom", "brooms"), "shell": ("shell", "shells"), "bata": ("child", "children"), "bulaklak": ("sampaguita", "sampaguitas"), "parol": ("parol", "parols"), "bote": ("bottle", "bottles"), "kalabaw": ("carabao", "carabaos"), "lapis": ("pencil", "pencils")}
def pic(k, x, y, s=1.0): return "<g transform='translate(%.1f %.1f) scale(%.3f)'>%s</g>" % (x - 20 * s, y - 20 * s, s, PIC[k])
def pl(k, n): return "%d %s" % (n, NAME[k][n != 1])


COIN = {"25c": (17, "#d9b98a"), "1": (20, "#dfe4e7"), "5": (23, "#dfe4e7"), "10": (25, "#dfe4e7"), "20": (28, "#e3c777")}
BILL = {"20": "#f4b98a", "50": "#eea7a2", "100": "#cdbce6", "200": "#bfe0b4", "500": "#f5d878", "1000": "#b5d2ee"}


def piso(a, cap, fig):
    s, x, W, y = "", 6, 0, 34
    for t in a:
        n = t.endswith("b"); v = t.rstrip("b"); w = 108 if n else 2 * COIN[v][0]
        if x > 6 and x + w > 480: W = max(W, x); x = 6; y += 66
        if n: s += "<rect x='%.1f' y='%d' width='108' height='50' rx='4' fill='%s' stroke='%s' stroke-width='2'/><rect x='%.1f' y='%d' width='98' height='40' rx='2' fill='none' stroke='#fff' stroke-width='2' stroke-opacity='.8'/>" % (x, y - 25, BILL[v], INK, x + 5, y - 20) + T(x + 54, y + 8, "₱" + "{:,}".format(int(v)), 22)
        else: r, c = COIN[v]; s += "<circle cx='%.1f' cy='%d' r='%d' fill='%s' stroke='%s' stroke-width='2'/><circle cx='%.1f' cy='%d' r='%d' fill='none' stroke='#fff' stroke-width='1.2'/>" % (x + r, y, r, c, INK, x + r, y, r - 4) + T(x + r, y + 5.5, "25¢" if "c" in v else "₱" + v, 13 if "c" in v else 16)
        x += w + 9
    return fig(s, int(max(W, x)), y + 34, "Philippine money: " + ", ".join("25-centavo coin" if "c" in t else "₱" + t.rstrip("b") + (" bill" if t.endswith("b") else " coin") for t in a), cap)


def hanay(a, cap, fig):
    s, y, W, lab = "", 24, 0, []
    for g in " ".join(a).split(" / "):
        k, z = g.split(); cr = 0; gap = []
        if "-" in z: n, cr = map(int, z.split("-"))
        else: v = [int(q) for q in z.split("+")]; n = sum(v); gap = [sum(v[:i]) for i in range(1, len(v))]
        x = 24; c = 0
        for i in range(n):
            if i in gap:
                x += 24; m = ([q for q in gap if q > i] or [n])[0] - i
                if x + 42 * (m - 1) > 480: y += 44; x = 24; c = 0
            elif c == 10: y += 44; x = 24; c = 0
            if x > 480: y += 44; x = 24; c = 0
            s += pic(k, x, y, .92); c += 1
            if i >= n - cr: s += "<path d='M%.1f %.1fL%.1f %.1f' stroke='%s' stroke-width='4' stroke-linecap='round'/>" % (x - 15, y + 15, x + 15, y - 15, RD)
            W = max(W, x + 24); x += 42
        lab.append(pl(k, n) + (", %d crossed out" % cr if cr else "")); y += 48
    return fig(s, int(W), y - 24, "; ".join(lab), cap)


def bilao(a, cap, fig):
    k = a[0]; g, n = map(int, a[1].split("x")); s = ""; per = 3 if g < 7 else 4; w = 124
    for i in range(g):
        cx = 62 + (i % per) * w; cy = 60 + (i // per) * w
        s += "<circle cx='%d' cy='%d' r='54' fill='#e6c78b' stroke='#8a5a32' stroke-width='6'/><circle cx='%d' cy='%d' r='46' fill='#f6e6c2' stroke='#c79c5a' stroke-width='1.6' stroke-dasharray='6 4'/>" % (cx, cy, cx, cy)
        cols = 1 if n == 1 else 2 if n < 5 else 3; rows = -(-n // cols); z = .8 if n < 5 else .64 if n < 7 else .54; st = 40 * z + 2
        for j in range(n):
            r, c = divmod(j, cols); m = cols if r < rows - 1 or n % cols == 0 else n % cols
            s += pic(k, cx + (c - (m - 1) / 2.0) * st, cy + (r - (rows - 1) / 2.0) * st, z)
    return fig(s, min(g, per) * w, (g + per - 1) // per * w - 2, "%d bilao trays with %s in each" % (g, pl(k, n)), cap)


def jeep(a, cap, fig):
    z = a[0]; two = "+" in z; p, q = map(int, re.split(r"[+/]", z)); n = p + q if two else q; h = -(-n // 2); w = 34
    W = h * w + 104; s = "<rect x='4' y='4' width='%d' height='110' rx='10' fill='#eef1f3' stroke='%s' stroke-width='3'/><path d='M%d 6Q%d 58 %d 112' fill='none' stroke='%s' stroke-width='3'/><path d='M%d 14L%d 26V92L%d 104Z' fill='#cfe5f3' stroke='%s' stroke-width='2'/>" % (W - 24, INK, h * w + 22, h * w + 32, h * w + 22, INK, W - 52, W - 24, W - 52, INK)
    for i in range(n):
        x = 12 + (i % h) * w; y = 10 if i < h else 74; on = i < p; c = "#e0663f" if on else "#3f86c6" if two else "#fff"
        s += "<rect x='%d' y='%d' width='30' height='34' rx='6' fill='%s' stroke='%s' stroke-width='1.8'/>" % (x, y, c, INK)
        if on or two: s += "<circle cx='%d' cy='%d' r='7.5' fill='#c98f62' stroke='%s' stroke-width='1.4'/><path d='M%d %dq9 -11 18 0z' fill='#fff' stroke='%s' stroke-width='1.3'/>" % (x + 15, y + 12, INK, x + 6, y + 30, INK)
    return fig(s, W, 118, "The seats of a jeepney from above, %d in all: %s" % (n, "%d and %d" % (p, q) if two else "%d taken" % p), cap)


MAT = {"r": ("#d23b3b", "red"), "w": ("#fff8e6", "white"), "b": ("#2f74b8", "blue"), "y": ("#f4c430", "yellow"), "g": ("#3d9a55", "green"), "o": ("#ef8a2c", "orange"), "p": ("#8f6cc0", "purple")}
def banig(a, cap, fig):
    s = ""
    for i, k in enumerate(a):
        x = 4 + i * 36
        if k == "?": s += "<rect x='%d' y='4' width='36' height='36' fill='#fff' stroke='%s' stroke-width='2.4' stroke-dasharray='5 4'/>" % (x, RD) + T(x + 18, 29, "?", 21, RD)
        else: s += "<rect x='%d' y='4' width='36' height='36' fill='%s' stroke='%s' stroke-width='1.8'/><path d='M%d 13H%dM%d 22H%dM%d 31H%d' stroke='#000' stroke-opacity='.18' stroke-width='2'/>" % ((x, MAT[k][0], INK) + (x + 2, x + 34) * 3)
    return fig(s, len(a) * 36 + 8, 44, "A strip of a woven mat: " + ", ".join("which color?" if k == "?" else MAT[k][1] for k in a), cap)


SH = [(0, 0), (-9, -9), (9, -9), (-9, 9), (9, 9), (0, -15), (0, 15), (-16, 0), (16, 0), (8, 0)]
def sungka(a, cap, fig):
    n = len(a); s = "<rect x='3' y='3' width='%d' height='76' rx='34' fill='#b9774a' stroke='%s' stroke-width='3'/>" % (n * 62 + 14, INK)
    for i, v in enumerate(a):
        x = 41 + i * 62; s += "<circle cx='%d' cy='35' r='26' fill='#7d4a26' stroke='%s' stroke-width='1.8'/>" % (x, INK)
        for j in range(int(v) if v != "?" else 0):
            dx, dy = (SH[j] if int(v) != 2 else SH[7 + j]); s += "<ellipse cx='%d' cy='%d' rx='5.4' ry='4.2' fill='#fff3df' stroke='#6b4226' stroke-width='1.2'/>" % (x + dx, 35 + dy)
        s += T(x, 73, v, 14, "#fff")
    return fig(s, n * 62 + 20, 82, "Houses of a sungka board with shells: " + ", ".join(a), cap)


def tala(a, cap, fig):
    s, y, W = "", 6, 0
    for t in a:
        n, v = t.rsplit(":", 1); k, lab = n.split("="); v = int(v); x = 156
        s += pic(k, 24, y + 18, .8) + T(46, y + 24, lab.replace("_", " "), 15, INK, "start") + "<path d='M140 %dV%d' stroke='%s' stroke-width='2'/>" % (y - 6, y + 40, INK)
        for i in range(v):
            if i % 5 == 4: s += "<path d='M%d %dL%d %d' stroke='%s' stroke-width='3.4' stroke-linecap='round'/>" % (x - 45, y + 30, x - 1, y + 6, RD); x += 10
            else: s += "<path d='M%d %dV%d' stroke='%s' stroke-width='3.4' stroke-linecap='round'/>" % (x, y + 4, y + 32, INK); x += 11
        s += T(max(x + 16, 290), y + 25, v, 18, GN); W = max(W, x + 34, 310); y += 46
    return fig(s, W, y - 4, "Tally table: " + ", ".join(t.rsplit(":", 1)[0].split("=")[1].replace("_", " ") + " " + t.rsplit(":", 1)[1] for t in a), cap)


def larawan(a, cap, fig):
    s, y, W = "", 6, 0
    for t in a:
        n, v = t.rsplit(":", 1); k, lab = n.split("="); s += T(4, y + 25, lab.replace("_", " "), 15, INK, "start") + "<path d='M100 %dV%d' stroke='%s' stroke-width='2.4'/>" % (y - 6, y + 40, INK)
        s += "".join(pic(k, 124 + 38 * i, y + 18, .82) for i in range(int(v))); W = max(W, 148 + 38 * (int(v) - 1)); y += 44
    return fig(s, max(W, 230), y, "Pictograph: " + ", ".join(t.rsplit(":", 1)[0].split("=")[1].replace("_", " ") + " " + t.rsplit(":", 1)[1] for t in a), cap)


FIG = {"piso": piso, "hanay": hanay, "bilao": bilao, "jeep": jeep, "banig": banig, "sungka": sungka, "tala": tala, "larawan": larawan}
