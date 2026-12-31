# -*- coding: utf-8 -*-
"""
Long explanations ("guides") for the units, one file per unit next to its JSON:
    content/us/math/grade-3/rounding.guide.md
They are kept apart from the JSON, so making a unit's questions again never removes the explanation.
sync_db.py puts the guide after body_html (first line "!replace": instead of body_html). Nothing else changes in the DB.

  python3 tools/guide.py check                 every guide (also run by tools/check.py)
  python3 tools/guide.py html FILE             the HTML of one guide
  python3 tools/guide.py next us/math [n]      units without a guide yet, in page order

Format
  ## Heading / ### Small heading         {3/4} {x + 5//3} = fraction         **bold**  *italic*
  - item          1. step                | a | b |  (first row = header; \\| = a bar)
  ::: Example title                      worked example; ? question, = answer, other lines = working
  ? 7 x 8 = ?
  7 x 5 = 35 ...
  = 56
  :::
  !array 7 8 5 | caption                 rows, columns, rows in the first colour (optional)
  !line 340 350 1 347 | caption          from, to, step, points...
  !bars 3/4 6/8 | caption                fraction bars of the same length
  !clock 3:25 5:50 | c     !jumps 3:40 20_min 4:00 15_min 4:15 | c     !grid 0,0,6,4 8,0,3,5 | c  (x,y,w,h in unit squares)
  !ruler 4 0 2.75 | c      !plot 2:1 2.25:3 | c (line plot)            !graph 5 40 Dog:35 Cat:20 | c (step, top, bars)
  !area 30 4 x 20 7 | c (area model, products are filled in)
  !angle 50 90 40+35 | c (angles; + = parts of one angle)     !poly ...=A~2,0,2,4 draws a dashed line on the shape
  !over 3/4 1/2 | c (1/2 of 3/4 in a square)      !cubes 4x3x1 4x3x3 | c (unit cubes: length x width x height)
  !xy 10 1 A,3,5 - B,3,1 6,2 | c (coordinate grid: greatest number, step, points; - joins two points)      10^3 = exponent
  !xy4 6 A,-3,4 B,2,-5 | c (four quadrants)   !ineq 0 10 >= 4 | c (solutions on a number line)
  !circle r5_cm d12_m | c    !sectors 16 | c (why A = pi r r)    !cross 50 x 130° | c (crossing lines; labels right top left bottom)
  !box 0 50 10 A:4,10,20,30,44 B:... | c (box plots: min, Q1, median, Q3, max)
  !para 60 a b c d e f g h | c (parallel lines, transversal)   !pyth 3 4 | c (squares on a right triangle)     2^−3 x^n 2^(3+4) = exponents, §AB §u = vectors with an arrow, x_1 a_(n−1) = small below
  !fn -4 6 -6 8 1 2 x^2-2*x-3 A,1,-4 x=1 | c (graphs; x from to, y from to, steps; ~ dashed, >x+1 shaded, @0:3 part, o,2,3 open dot, .A / ^A name below / above;
      r:4*sin(3*t)@0:pi polar curve, c:5*cos(t);3*sin(t)@0:2*pi curve with x and y)      [[1 2; 3 4]] matrix, [[|1 2; 3 4|]] determinant
  !mul x 5 / x -2 / x^2 5x -2x -10 | c (multiplication grid with letters)
  !geo A=0,0 B=4,0 C=1,3 [ABC] AB:7_cm BC*1 ~AC <BAC:40° (A:2 )ABC AB> AB<> | c (free drawing, see geo())
  !bell 100 15 115:130 -:85 | c (bell curve, shaded parts)   !fn 0 2*pi -1 1 pi/2 1 sin(x) | c (marks in π)
  !hund 50 45 | c (grids of 100 squares)
  !ten 8+2 3 | c (ten frames)   !blocks 243 2,4,13 | c (base-ten blocks)   !pairs 8 7 5+3 | c   !coins 25 10 $1 | c
  !pics !flow !cycle !draw = pictures for science, see guide_sci.py
  !usa !map !time = maps with real coastlines and timelines, see guide_map.py
  ``` programs with their output, !robot !bits !cells !pixel !chart !tree !net !gate = computer science, see guide_cs.py
  !ukcoins !pw !square !gattegno !beads !turns !balance !jugs !solids !track = British primary classroom, see guide_uk.py
  !aucoins !mab !empty !gmap !spin !bag !scale !tally !picto !trend !prot !cnet !thermo !dial !mgrid = Australian classroom, see guide_au.py; in au/ write 4536 and 45 307, never a comma
  !cacoins !rack !rods !pan !cal = Ontario classroom, see guide_ca.py; in ca-* also 4536 and 45 307
  !nzcoins !sticks !slav !houses !tuku = New Zealand classroom, see guide_nz.py; in nz/ also 4536 and 45 307
  !euro !branch !board !sum !iecal = Irish classroom, !pic name = a labelled picture of the figure packs, see guide_ie.py
  !pie !fcirc !long (pie chart, circles in equal parts, long multiplication) !sgd !nb !discs !model = Singapore classroom (coins, number bonds, number discs, bar models), see guide_sg.py; in sg/ also 4536 and 45 307
  !rupees !mala !tilli !cheez !thali !toran !kolam !lakh !dice !chitra = Indian classroom (money, ganitmala, stick bundles, things, plates, toran, kolam, picture graphs, lakhs and crores), see guide_in.py; in in/ write 1,23,456
  !rand !flard !io !ry !kraal !ubu !taxi !frame !pict = South African classroom (money, Flard cards, flow diagrams, rows of things, kraals, beadwork, taxi seats, counting frame, pictographs), see guide_za.py; in za/ write 1 000, 2,5, R12,50 and (3; 4)
  !piso !hanay !bilao !jeep !banig !sungka !tala !larawan = Philippine classroom (money, rows of things, equal groups on trays, jeepney seats, mat patterns, sungka houses, tally table, pictograph), see guide_ph.py
  !zwanzig !tafel !mauer !haus !karo !zerlege !stellen = German classroom, see guide_eu.py (Thai: !baht !tang !han !khit !patithin !thaep !lai !lak !rup …, guide_th.py); in de/ fr/ es/ write 0,5 and 12 345, in de/ also 3 · 4 and 12 : 3
  !posee !potence !barres !compar !file !graine !tableau = French classroom, see guide_fr.py; in fr/ write 1 000, 2,5, « … », a space before : ; ? !
  !suma !resta !por !caja !panel !regletas !escalera !tramos !valor !barras !compara = Spanish classroom, see guide_es.py; in es/ write 4536, 12 345, 2,5, 12 : 3, « … »
  !armada !chave !dourado !qvl !reais !folhinha !malha !linha !barrinhas !lado = Brazilian classroom, see guide_br.py; in br/ write 4.536, 2,5, 12 ÷ 3, R$ 3,50, 25%, « … »
  !cuenta !galera !pesos !maya !papel !mes !canastas !tira !lugar = Mexican classroom, see guide_mx.py; in mx/ write 4 536, 2.5, 12 ÷ 3, $3.50, “ … ”
  !casita !billetes !truco !rayuela !guarda !bandejas = Argentine classroom, see guide_ar.py; in ar/ write 4536, 12.000, 2,5, 12 : 3, $2.500, « … » (voseo)
  !won !yut !sero !nanum !gareu !dal !muk !gonggi = Korean classroom, see guide_kr.py; in kr/ write 4536, 12,345, 2.5, 17 ÷ 5 = 3…2, 3500원, ‘ … ’
  !tien !dattinh !chia !sodo !oanquan !gachbong !lich !quetinh !bi !luoi !tranh !canthang !bando !hang !kiemdem !daso !tachgop !sosanh !dia = Vietnamese classroom, see guide_vn.py
  !rupiah !peta !gambar !timbang !susun !porogapit !congklak !batik !kalender !lidi !kelereng !anyam !nilai !turus !petak !bagian !banding !piring = Indonesian classroom, see guide_id.py; in id/ write 4.536, 2,5, 12 : 3, Rp3.500
  !riesenrad !ergaenze !hoehen !monatsblatt !fluss = Austrian classroom, see guide_at.py
  !franken !gondeln !wegweiser !profil !fahrplan !kreuz !jass !rechenstrich !schriftlich !dreisatz ... = Swiss classroom, see guide_ch.py; in ch/ write 4500 or 4’500, 2.5, 12 : 3, 3 × 4 (Gymnasium 3 · 4), 3.50 Fr., « … », no ß
  !talhop !tiervenhus !opstil !trappe !kontanter !maaned !klodser !perler ... = Danish classroom, see guide_dk.py; in dk/ write 4.536, 2,5, 12 : 3, 3 · 4
  !tallhopp !tallvenn !oppstill !deling !kroner !kalenderark !gradestokk !strikk ... = Norwegian classroom, see guide_no.py; in no/ write 4 536, 2,5, 12 : 3, 3 · 4
  !hopp !talhus !uppst !kortdiv !kronor !almanacka !triangel ... = Swedish classroom, see guide_se.py; in se/ write 4 536, 2,5, 12 : 3, 3 × 4 (from åk 7: 3 · 4)
  !liczydlo !skoki !domek !rozbij !pisemnie !podziel !graf !drzewko !zlote !kartka !patyczki !schody ... = Polish classroom, see guide_pl.py; in pl/ write 4536, 12 500, 2,5, 12 : 3, 3 · 4
  !rek !lijn !huis !splits !kolom !cijfer !staart !hap !vtab !geld !maand !lijnbus !tulp !trap !rij !strook !verschil !bakjes !turf !beeld !stip !weeg !kaart = Dutch classroom, see guide_nl.py; in nl/ write 4536, 12.000, 2,5, 12 : 3, € 3,50, 25%
  !colonna !divisione !abaco !scala !regoli !linea !tabella !barre !confronta = Italian classroom, see guide_it.py; in it/ write 4536, 12 000, 2,5, 12 : 3, 3,50 €, P(3; 5), « … »
  !mark !steps, "> text to read" with ==highlight== ~~second highlight~~: for language, see guide_ela.py
  !poly 0,0;4,0;4,2;0,2=A | c              !strip 8:8 8:8 -5:5 / ?:19 | c (bar model; - = taken away, / = next bar)
"""
import glob, html, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
CONTENT = os.path.join(ROOT, "content")
EXT = ".guide.md"
MIN_WORDS = 450
G, O, INK = "#006633", "#d98a1f", "#2b2b2b"


def inline(s):
    if "`" in s:   # `code` = one line of code
        return "".join("<span class='code g-ic'>%s</span>" % html.escape(z, quote=False).replace("'", "&#39;") if i % 2 else (inline(z) if z.strip() else "") for i, z in enumerate(s.split("`")))
    s = re.sub(r'"([^"]*)"', r"“\1”", html.escape(s, quote=False)).replace("'", "’").replace("&amp;#123;", "&#123;").replace("&amp;#125;", "&#125;")
    def mx(m):
        r = [z.split() for z in m.group(2).split(";")]
        return "<span class='mx m%d%s'>%s</span>" % (len(r[0]), " det" if m.group(1) == "|" else "", "".join("<span>%s</span>" % c for z in r for c in z))
    s = re.sub(r"\[\[(\|?)([^\[\]]+?)\|?\]\]", mx, s)
    s = re.sub(r"(?<=\S) ([=<>≤≥≈≠−+×÷·±]|&lt;|&gt;) (?=\S)", " \\1\u00a0", s)   # a line may end before a sign, not after it
    s = re.sub(r"(?<=\d) : (?=\d)", "\u00a0:\u00a0", s)   # a ratio stays together
    s = re.sub(r"(?<![\d.^])(\d+) ?(\{\d+/\d+\})", r"<span style='white-space:nowrap'>\1\2</span>", s)   # a mixed number stays together
    s = re.sub(r"(?<![\w>])−(\{[^{}]+\})", r"<span style='white-space:nowrap'>−\1</span>", s)
    s = re.sub(r"\{([\w.^]+)/([\w.^]+)\}", r"<span class='fr'><span class='fn'>\1</span><span class='fd'>\2</span></span>", s)
    s = re.sub(r"\{([^{}]+?)//([^{}]+)\}", r"<span class='fr'><span class='fn' style='align-self:stretch;text-align:center;border-bottom:.09em solid'>\1</span><span class='fd' style='border:0'>\2</span></span>", s)
    s = re.sub(r"\blog_(\d+|\w|\([^()]+\))", lambda m: "log<sub>%s</sub>" % m.group(1).strip("()"), s)
    s = re.sub(r"(?<![A-Za-z])([A-Za-z])_(\d+|[A-Za-z])\^(\d+|[A-Za-z]|\([^()]+\))", lambda m: "%s<sub>%s</sub><sup>%s</sup>" % (m.group(1), m.group(2), m.group(3).strip("()")), s)   # C_10^3
    s = re.sub(r"(?<![A-Za-z])([A-Za-z])_([a-z]{2,}(?![\w])|\d+|\w|\([^()]+\))", lambda m: m.group(1) + "<sub>%s</sub>" % m.group(2).strip("()"), s)
    s = re.sub(r"([\w)])\^\(([^()]+)\)", r"\1<sup>\2</sup>", s)
    s = re.sub(r"([\w)])\^([−-]?(?:\d+|[A-Za-z]))", lambda m: m.group(1) + "<sup>%s</sup>" % m.group(2).replace("-", "−"), s)
    s = re.sub(r"§([A-Za-z0]+′?)", r"<span class='vec'>\1</span>", s)   # §AB = a vector
    s = re.sub(r"==(\S.*?)==", r"<mark class='g-h1'>\1</mark>", s)
    s = re.sub(r"~~(\S.*?)~~", r"<mark class='g-h2'>\1</mark>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return re.sub(r"(?<![\w*])\*((?:[^*<>]|</?b>|</?mark[^>]*>)+?)\*(?![A-Za-z0-9_*\u00c0-\u024f\u1e00-\u1eff])", r"<i>\1</i>", s)


def fig(svg, w, h, label, cap):
    return ("<figure class='sn-fig'><svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 %d %d' width='%d' height='%d' role='img' aria-label='%s'>%s</svg>"
            "<figcaption>%s</figcaption></figure>") % (w, h, w, h, html.escape(label).replace("&#x27;", "’"), svg, inline(cap))


def array(a, cap):
    r, c = int(a[0]), int(a[1]); k = int(a[2]) if len(a) > 2 else r
    s = "".join("<circle cx='%d' cy='%d' r='9' fill='%s'/>" % (18 + 26 * j, 18 + 26 * i + (10 if i >= k else 0), G if i < k else O)
                for i in range(r) for j in range(c))
    lab = "%d rows of %d dots" % (r, c) + (", split into %d rows and %d rows" % (k, r - k) if k < r else "")
    return fig(s, 26 * c + 10, 26 * r + 10 + (10 if k < r else 0), lab, cap)


def line(a, cap):
    """number line with whole numbers or decimals: from, to, step, points..."""
    from fractions import Fraction as F
    lo, hi, st = map(F, a[:3]); pts = [F(x) for x in a[3:]]; dp = max(len(x.partition(".")[2]) for x in a[:2])
    lab = lambda v, t=None: (t if t and "." in t else "{:,.{}f}".format(float(v), dp)).replace("-", "−")
    n = int((hi - lo) / st); W = 560; x = lambda v: 40 + (W - 80) * float((v - lo) / (hi - lo))
    s = "<path d='M20 52H%d' stroke='%s' stroke-width='2.5'/>" % (W - 20, INK)
    for i in range(n + 1):
        v = lo + i * st; big = i in (0, n) or (2 * i == n and not dp and v.denominator == 1)
        s += "<path d='M%.1f %dV%d' stroke='%s' stroke-width='2'/>" % (x(v), 40 if big else 46, 64 if big else 58, INK)
        if big:
            s += "<text x='%.1f' y='84' text-anchor='middle' font-size='16' fill='%s'>%s</text>" % (x(v), INK, lab(v))
    for p, t in zip(pts, a[3:]):
        s += "<circle cx='%.1f' cy='52' r='7' fill='%s'/><text x='%.1f' y='30' text-anchor='middle' font-size='17' font-weight='700' fill='%s'>%s</text>" % (x(p), G, x(p), G, lab(p, t))
    return fig(s, W, 94, "number line from %s to %s with %s marked" % (lab(lo), lab(hi), ", ".join(a[3:])), cap)


def bars(a, cap):
    s, y, W = "", 6, 400
    for f in a:
        n, d = map(int, f.split("/")); w = W / d
        for i in range(d):
            s += "<rect x='%.1f' y='%d' width='%.1f' height='34' fill='%s' stroke='%s' stroke-width='2'/>" % (4 + i * w, y, w, "#9fd0b4" if i < n else "#fff", INK)
        s += "<text x='%d' y='%d' font-size='18' font-weight='700' fill='%s'>%s</text>" % (W + 16, y + 23, INK, f)
        y += 46
    return fig(s, W + 64, y, "fraction bars of the same length: " + ", ".join(a), cap)


def clock(a, cap):
    import math
    s = ""
    for k, t in enumerate(a):
        h, m = map(int, t.split(":")); cx, cy = 85 + 180 * k, 85
        pt = lambda d, r: (cx + r * math.sin(math.radians(d)), cy - r * math.cos(math.radians(d)))
        s += "<circle cx='%d' cy='%d' r='78' fill='#fff' stroke='%s' stroke-width='3'/>" % (cx, cy, INK)
        for i in range(60):
            (x1, y1), (x2, y2) = pt(6 * i, 76), pt(6 * i, 67 if i % 5 == 0 else 71)
            s += "<path d='M%.1f %.1fL%.1f %.1f' stroke='%s' stroke-width='%s'/>" % (x1, y1, x2, y2, INK, 2 if i % 5 == 0 else 1)
        for i in range(1, 13):
            x, y = pt(30 * i, 56); s += "<text x='%.1f' y='%.1f' text-anchor='middle' font-size='15' fill='%s'>%d</text>" % (x, y + 5, INK, i)
        x, y = pt(30 * (h % 12) + m / 2, 36); s += "<path d='M%d %dL%.1f %.1f' stroke='%s' stroke-width='6' stroke-linecap='round'/>" % (cx, cy, x, y, INK)
        x, y = pt(6 * m, 63); s += "<path d='M%d %dL%.1f %.1f' stroke='#c0392b' stroke-width='3.5' stroke-linecap='round'/>" % (cx, cy, x, y)
        s += "<circle cx='%d' cy='%d' r='5' fill='%s'/><text x='%d' y='190' text-anchor='middle' font-size='18' font-weight='700' fill='%s'>%s</text>" % (cx, cy, INK, cx, G, t)
    return fig(s, 180 * len(a) - 10, 198, "clocks showing " + ", ".join(a), cap)


def jumps(a, cap):
    """stops and the labels of the jumps in turn: 3:40 20 4:00 15 4:15 (use _ for a space)"""
    a = [x.replace("_", " ") for x in a]; stops, labs = a[::2], a[1::2]; W = 560; gap = (W - 100) / (len(stops) - 1)
    s = "<path d='M20 78H%d' stroke='%s' stroke-width='2.5'/>" % (W - 20, INK)
    for i, t in enumerate(stops):
        x = 50 + gap * i
        s += "<path d='M%.1f 70V86' stroke='%s' stroke-width='2.5'/><text x='%.1f' y='108' text-anchor='middle' font-size='17' font-weight='700' fill='%s'>%s</text>" % (x, INK, x, INK, t)
        if i < len(labs):
            s += "<path d='M%.1f 68Q%.1f 4 %.1f 68' fill='none' stroke='%s' stroke-width='2.5'/><text x='%.1f' y='26' text-anchor='middle' font-size='16' font-weight='700' fill='%s'>%s</text>" % (x + 3, x + gap / 2, x + gap - 3, G, x + gap / 2, G, labs[i])
    return fig(s, W, 118, "line with jumps: " + ", ".join(a), cap)


def grid(a, cap):
    """rectangles of unit squares: x,y,w,h ..."""
    R = [tuple(map(int, x.split(","))) for x in a]; U = 28; col = ["#9fd0b4", "#f6d9a8", "#b9d3ee", "#e6c6dd"]
    s = ""
    for k, (x, y, w, h) in enumerate(R):
        for i in range(w):
            for j in range(h):
                s += "<rect x='%d' y='%d' width='%d' height='%d' fill='%s' stroke='#fff' stroke-width='1.5'/>" % (4 + U * (x + i), 4 + U * (y + j), U, U, col[k % 4])
        s += "<rect x='%d' y='%d' width='%d' height='%d' fill='none' stroke='%s' stroke-width='2.5'/>" % (4 + U * x, 4 + U * y, U * w, U * h, INK)
    return fig(s, U * max(x + w for x, y, w, h in R) + 8, U * max(y + h for x, y, w, h in R) + 8,
               "rectangles on a grid: " + ", ".join("%d by %d" % (w, h) for x, y, w, h in R), cap)


def over(a, cap):
    """one whole: first fraction as columns, second fraction as rows; the overlap is dark"""
    (n, d), (m, e) = [tuple(map(int, x.split("/"))) for x in a]; S = 220; s = ""; w, h = S / d, S / e
    for i in range(d):
        for j in range(e):
            col = "#4f9d73" if i < n and j < m else "#cfe8d8" if i < n else "#fff"
            s += "<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' fill='%s' stroke='%s' stroke-width='1.6'/>" % (6 + w * i, 6 + h * j, w, h, col, INK)
    s += "<text x='%.1f' y='%d' text-anchor='middle' font-size='18' font-weight='700' fill='%s'>%s</text><text x='%d' y='%.1f' font-size='18' font-weight='700' fill='%s'>%s</text>" % (
        6 + w * n / 2, S + 30, G, a[0], S + 14, 12 + h * m / 2, G, a[1])
    return fig(s, S + 60, S + 38, "square cut into %d columns and %d rows, %d of %d parts dark" % (d, e, n * m, d * e), cap)


def xy(a, cap):
    """coordinate grid: max step, then A,3,5 (named point), 3,5 (point) or - (joins the points before and after)"""
    top, st = int(a[0]), int(a[1]); n = top // st; S = 26 if n <= 10 else 22; W = S * n; x = lambda v: 34 + W * v / top; y = lambda v: 14 + W - W * v / top
    s = "".join("<path d='M%.1f %.1fV%.1fM%.1f %.1fH%.1f' stroke='#cfd8d2' stroke-width='1.2'/>" % (x(i * st), y(0), y(top), x(0), y(i * st), x(top)) for i in range(n + 1))
    s += "<path d='M%.1f %.1fV%.1fH%.1f' fill='none' stroke='%s' stroke-width='2.5'/>" % (x(0), y(top) - 6, y(0), x(top) + 6, INK)
    for i in range(n + 1):
        if n <= 12 or i % 2 == 0:
            s += "<text x='%.1f' y='%.1f' text-anchor='middle' font-size='14' fill='%s'>%d</text>" % (x(i * st), y(0) + 19, INK, i * st)
            if i:
                s += "<text x='%.1f' y='%.1f' text-anchor='end' font-size='14' fill='%s'>%d</text>" % (x(0) - 7, y(i * st) + 5, INK, i * st)
    last, join, L, D = None, False, "", []
    for t in a[2:]:
        if t == "-":
            join = True; continue
        q = t.split(","); nm = q.pop(0) if len(q) == 3 else ""; P = (float(q[0]), float(q[1])); D.append("(%s, %s)" % tuple(q))
        if join:
            L += "<path d='M%.1f %.1fL%.1f %.1f' stroke='%s' stroke-width='3'/>" % (x(last[0]), y(last[1]), x(P[0]), y(P[1]), O)
        join = False; last = P
        s += "" if not nm else "<text x='%.1f' y='%.1f' font-size='16' font-weight='700' fill='%s'>%s</text>" % (x(P[0]) + 8, y(P[1]) - 8, G, nm.replace("_", " "))
        L += "<circle cx='%.1f' cy='%.1f' r='5.5' fill='%s'/>" % (x(P[0]), y(P[1]), G)
    return fig(s + L, W + 66, W + 40, "coordinate grid with points " + ", ".join(D), cap)


def cubes(a, cap):
    """boxes of unit cubes side by side: 4x3x2 (length x width x height)"""
    s, X, U, K = "", 8, 30, 14; B = [tuple(map(int, t.split("x"))) for t in a]; H = max(h * U + w * K for l, w, h in B)
    for l, w, h in B:
        y0 = 8 + H - h * U; q = lambda pts, c: "<path d='M%sZ' fill='%s' stroke='%s' stroke-width='1.6' stroke-linejoin='round'/>" % ("L".join("%d %d" % z for z in pts), c, INK)
        for i in range(l):
            for j in range(h):
                x, y = X + U * i, y0 + U * j; s += q([(x, y), (x + U, y), (x + U, y + U), (x, y + U)], "#a9d6ba")
            for k in range(w):
                x, y = X + U * i + K * k, y0 - K * k; s += q([(x, y), (x + U, y), (x + U + K, y - K), (x + K, y - K)], "#dcefe3")
        for j in range(h):
            for k in range(w):
                x, y = X + U * l + K * k, y0 + U * j - K * k; s += q([(x, y), (x + K, y - K), (x + K, y - K + U), (x, y + U)], "#6fb48d")
        X += U * l + K * w + 34
    return fig(s, X - 24, H + 16, "boxes of unit cubes: " + ", ".join(x.replace("x", " by ") for x in a), cap)


def mixed(v):
    from fractions import Fraction as F
    f = F(v).limit_denominator(16); w, r = divmod(f, 1)
    c = {F(1, 4): "¼", F(1, 2): "½", F(3, 4): "¾", F(1, 8): "⅛", F(3, 8): "⅜", F(5, 8): "⅝", F(7, 8): "⅞"}.get(r, "") if r else ""
    return ("%d" % w if w or not r else "") + c


def angle(a, cap):
    """angles side by side; 40+35 = one angle in two parts, 0 <= sum <= 180"""
    import math
    s, X = "", 0
    for t in a:
        parts = [int(x) for x in t.split("+")]; tot = sum(parts); L = 105
        left = max(0, -math.cos(math.radians(tot))) * L; cx, cy = X + 16 + left, 122
        pt = lambda d, r: (cx + r * math.cos(math.radians(d)), cy - r * math.sin(math.radians(d)))
        run = 0
        for k, q in enumerate(parts):
            r = 34 if len(parts) == 1 else 34 + 7 * k; x0, y0 = pt(run, r); x1, y1 = pt(run + q, r)
            col = (G, O, "#3b6ea5")[k % 3]
            if q == 90 and len(parts) == 1:
                s += "<path d='M%.1f %.1fv-16h-16' fill='none' stroke='%s' stroke-width='2.5'/>" % (cx + 16, cy, col)
            else:
                s += "<path d='M%.1f %.1fA%d %d 0 0 0 %.1f %.1f' fill='none' stroke='%s' stroke-width='3'/>" % (x0, y0, r, r, x1, y1, col)
            tx, ty = pt(run + q / 2, r + (22 if q > 25 else 34))
            s += "<text x='%.1f' y='%.1f' text-anchor='middle' font-size='15' font-weight='700' fill='%s'>%d°</text>" % (tx, ty + 5, col, q)
            run += q
        run = 0
        for q in [0] + parts:
            run += q; x, y = pt(run, L)
            s += "<path d='M%.1f %.1fL%.1f %.1f' stroke='%s' stroke-width='3' stroke-linecap='round'/>" % (cx, cy, x, y, INK)
        s += "<circle cx='%.1f' cy='%d' r='4.5' fill='%s'/>" % (cx, cy, INK)
        X = cx + L + 14
    return fig(s, X, 134, "angles of " + ", ".join(x.replace("+", " and ") + " degrees" for x in a), cap)


def ruler(a, cap):
    """inches on the ruler, start and end of the object"""
    n, lo, hi = int(a[0]), float(a[1]), float(a[2]); U = 100
    s = "<rect x='%.1f' y='8' width='%.1f' height='20' rx='4' fill='%s'/><rect x='6' y='36' width='%d' height='56' fill='#fdf3da' stroke='%s' stroke-width='2'/>" % (14 + U * lo, U * (hi - lo), O, U * n + 16, INK)
    for i in range(4 * n + 1):
        x = 14 + U * i / 4; L = 30 if i % 4 == 0 else 20 if i % 2 == 0 else 12
        s += "<path d='M%.1f 36v%d' stroke='%s' stroke-width='2'/>" % (x, L, INK)
        if i % 4 == 0:
            s += "<text x='%.1f' y='84' text-anchor='middle' font-size='15' fill='%s'>%d</text>" % (x, INK, i // 4)
    for v in (lo, hi):
        s += "<path d='M%.1f 6V46' stroke='#c0392b' stroke-width='2' stroke-dasharray='4 3'/>" % (14 + U * v)
    return fig(s, U * n + 28, 98, "strip from %s to %s on a ruler in quarter inches" % (mixed(lo), mixed(hi)), cap)


def plot(a, cap):
    """line plot: value:count ... (values in quarters)"""
    P = [(float(x.split(":")[0]), int(x.split(":")[1])) for x in a]; top = max(c for v, c in P); W = 76; H = 22 * top + 14
    s = "<path d='M10 %dH%d' stroke='%s' stroke-width='2.5'/>" % (H, W * len(P) + 10, INK)
    for i, (v, c) in enumerate(P):
        x = 10 + W * (i + .5)
        s += "<path d='M%.1f %dv8' stroke='%s' stroke-width='2'/><text x='%.1f' y='%d' text-anchor='middle' font-size='21' fill='%s'>%s</text>" % (x, H, INK, x, H + 28, INK, mixed(v))
        s += "".join("<text x='%.1f' y='%d' text-anchor='middle' font-size='19' font-weight='700' fill='%s'>X</text>" % (x, H - 5 - 22 * j, G) for j in range(c))
    return fig(s, W * len(P) + 20, H + 34, "line plot: " + ", ".join("%d at %s" % (c, mixed(v)) for v, c in P), cap)


def graph(a, cap):
    """bar graph: step top name:value ..."""
    st, top = int(a[0]), int(a[1]); B = [x.rsplit(":", 1) for x in a[2:]]; W = 50 + 90 * len(B); H = 26 * (top // st); y = lambda v: 12 + H - H * v / top
    s = ""
    for v in range(0, top + 1, st):
        s += "<path d='M44 %.1fH%d' stroke='%s' stroke-width='%s'/><text x='36' y='%.1f' text-anchor='end' font-size='14' fill='%s'>%d</text>" % (y(v), W, INK if v == 0 else "#cfc8bb", 2 if v == 0 else 1, y(v) + 5, INK, v)
    for i, (n, v) in enumerate(B):
        v = float(v); x = 66 + 90 * i
        s += "<rect x='%d' y='%.1f' width='50' height='%.1f' fill='%s'/><text x='%d' y='%d' text-anchor='middle' font-size='%.3g' fill='%s'>%s</text>" % (x, y(v), H * v / top, "#5aa57d", x + 25, H + 32, min(15, 150 / max(map(len, [b[0] for b in B]))), INK, n.replace("_", " "))
    return fig(s, W + 6, H + 42, "bar graph: " + ", ".join("%s %s" % (n.replace("_", " "), v) for n, v in B), cap)


def poly(a, cap):
    """shapes side by side; corners x,y joined by ; and the name after =  (0,0;4,0;4,2;0,2=A)"""
    U, X, s, H = 24, 14, "", 0; names = []
    for t in a:
        pts, _, n = t.partition("="); P = [tuple(map(float, p.split(","))) for p in pts.split(";")]; names.append(n.split("~")[0].replace("_", " "))
        H = max(H, max(p[1] for p in P))
    for t in a:
        pts, _, n = t.partition("="); n, _, ds = n.partition("~")
        P = [tuple(map(float, p.split(","))) for p in pts.split(";")]; w = max(p[0] for p in P)
        s += "<path d='M%sZ' fill='#dcefe3' stroke='%s' stroke-width='2.5' stroke-linejoin='round'/>" % ("L".join("%.1f %.1f" % (X + U * x, 8 + U * y) for x, y in P), INK)
        s += "<text x='%.1f' y='%.1f' text-anchor='middle' font-size='16' font-weight='700' fill='%s'>%s</text>" % (X + U * w / 2, U * H + 32, G, n.replace("_", " "))
        for d in filter(None, ds.split("~")):
            q = list(map(float, d.split(",")))
            s += "<path d='M%.1f %.1fL%.1f %.1f' stroke='%s' stroke-width='2.5' stroke-dasharray='6 5'/>" % (X + U * q[0], 8 + U * q[1], X + U * q[2], 8 + U * q[3], O)
        X += U * w + 34
    return fig(s, X - 20, U * H + 42, "shapes " + ", ".join(names), cap)


def strip(a, cap):
    """bar model: label:size ... ; a label that starts with - is taken away; two bars are split by /"""
    s, y, W = "", 6, 460; rows = [[]]
    for x in a:
        rows.append([]) if x == "/" else rows[-1].append((x.rsplit(":", 1)[0].replace("_", " "), float(x.rsplit(":", 1)[1])))
    big = max(sum(v for n, v in r) for r in rows)
    for r in rows:
        x = 6
        for n, v in r:
            w = W * v / big; off = n.startswith("-")
            s += "<rect x='%.1f' y='%d' width='%.1f' height='40' fill='%s' stroke='%s' stroke-width='2'%s/><text x='%.1f' y='%d' text-anchor='middle' font-size='17' font-weight='700' fill='%s'>%s</text>" % (
                x, y, w, "#fff" if off else "#dcefe3", INK, " stroke-dasharray='6 4'" if off else "", x + w / 2, y + 26, INK, n.lstrip("-"))
            x += w
        y += 52
    return fig(s, W + 12, y - 4, "bar model: " + " / ".join(", ".join(n.lstrip("-") for n, v in r) for r in rows), cap)


def hund(a, cap):
    """grids of 100 squares with n shaded (filled column by column)"""
    s = ""
    for k, n in enumerate(a):
        n = int(n); X = 4 + 190 * k
        for i in range(100):
            s += "<rect x='%d' y='%d' width='17' height='17' fill='%s' stroke='#8fa396' stroke-width='.8'/>" % (X + 17 * (i // 10), 4 + 17 * (i % 10), "#6fb48d" if i < n else "#fff")
        s += "<rect x='%d' y='4' width='170' height='170' fill='none' stroke='%s' stroke-width='2.5'/><text x='%d' y='198' text-anchor='middle' font-size='17' font-weight='700' fill='%s'>%s</text>" % (X, INK, X + 85, G, "1" if n == 100 else "0.%02d" % n)
    return fig(s, 190 * len(a) - 12, 206, "grids of 100 squares with %s shaded" % " and ".join(a), cap)


def area(a, cap):
    """area model, not to scale: rows x columns, e.g. 30 4 x 20 7"""
    k = a.index("x"); R, C = [[float(v) if "." in v else int(v) for v in t] for t in (a[:k], a[k + 1:])]
    hs = [92 if i == 0 and len(R) > 1 else 62 for i in range(len(R))]; ws = [max(90, 170 - 50 * j) for j in range(len(C))]
    col = ["#9fd0b4", "#f6d9a8", "#b9d3ee", "#e6c6dd", "#d9e8a8", "#f3c1b8", "#cfd3d8", "#fff2b3"]; s, y, n = "", 30, 0
    for i, r in enumerate(R):
        x = 60; s += "<text x='50' y='%d' text-anchor='end' font-size='18' font-weight='700' fill='%s'>%s</text>" % (y + hs[i] / 2 + 6, INK, format(r, ","))
        for j, c in enumerate(C):
            if i == 0:
                s += "<text x='%d' y='22' text-anchor='middle' font-size='18' font-weight='700' fill='%s'>%s</text>" % (x + ws[j] / 2, INK, format(c, ","))
            s += "<rect x='%d' y='%d' width='%d' height='%d' fill='%s' stroke='%s' stroke-width='2'/><text x='%d' y='%d' text-anchor='middle' font-size='19' fill='%s'>%s</text>" % (
                x, y, ws[j], hs[i], col[n % 8], INK, x + ws[j] / 2, y + hs[i] / 2 + 6, INK, format(r * c if isinstance(r * c, int) else float("%.6f" % (r * c)), ",").replace(".0", "") if r * c == int(r * c) else format(float("%.6f" % (r * c)), ","))
            x += ws[j]; n += 1
        y += hs[i]
    return fig(s, 62 + sum(ws), y + 2, "area model: %s times %s" % (" + ".join(map(str, R)), " + ".join(map(str, C))), cap)


def ten(a, cap):
    """ten frames: 8 8+2 3 (8+2 = 8 in the first colour and 2 in the second)"""
    s, x = "", 6
    for f in a:
        n, m = (list(map(int, f.split("+"))) + [0])[:2]
        for i in range(10):
            cx, cy = x + 34 * (i % 5), 6 + 34 * (i // 5)
            s += "<rect x='%d' y='%d' width='34' height='34' fill='#fff' stroke='%s' stroke-width='2'/>" % (cx, cy, INK)
            if i < n + m:
                s += "<circle cx='%d' cy='%d' r='12' fill='%s'/>" % (cx + 17, cy + 17, G if i < n else O)
        x += 190
    return fig(s, x - 14, 80, "ten frames with " + ", ".join(a), cap)


def blocks(a, cap):
    """base-ten blocks: 243 or 2,4,13 (hundreds, tens, ones); several numbers one below the other"""
    s, y, W = "", 6, 0
    for t in a:
        h, d, o = map(int, t.split(",")) if "," in t else (int(t) // 100, int(t) // 10 % 10, int(t) % 10)
        x = 6
        for i in range(h):
            s += "<rect x='%d' y='%d' width='70' height='70' fill='#dcefe3' stroke='%s' stroke-width='1.5'/>" % (x, y, G)
            s += "<path d='%s' stroke='%s' stroke-width='.6' fill='none'/>" % ("".join("M%d %dv70M%d %dh70" % (x + 7 * k, y, x, y + 7 * k) for k in range(1, 10)), G)
            x += 76
        x += 6 if h else 0
        for i in range(d):
            s += "<rect x='%d' y='%d' width='8' height='70' fill='#f6d9a8' stroke='%s' stroke-width='1.2'/><path d='%s' stroke='%s' stroke-width='.8'/>" % (x, y, O, "".join("M%d %dh8" % (x, y + 7 * k) for k in range(1, 10)), O)
            x += 13
        x += 10 if d else 0
        for i in range(o):
            s += "<rect x='%d' y='%d' width='9' height='9' fill='#b9d3ee' stroke='#2f6db0' stroke-width='1.2'/>" % (x + 13 * (i // 5), y + 14 * (i % 5))
        x += 13 * ((o + 4) // 5)
        W, y = max(W, x), y + 84
    return fig(s, W + 6, y - 6, "base-ten blocks: " + " and ".join(a), cap)


def pairs(a, cap):
    """counters in pairs: 8 7 5+3 (5+3: two colours)"""
    s, x = "", 8
    for f in a:
        n, m = (list(map(int, f.split("+"))) + [0])[:2]; e = []
        for k, c in ((n, G), (m, O)):
            for i in range(k):
                s += "<circle cx='%d' cy='%d' r='12' fill='%s'/>" % (x + 14 + 32 * (i // 2), 20 + 32 * (i % 2), c)
            x += 32 * ((k + 1) // 2) + (14 if m and c == G else 0)
        x += 40
    return fig(s, x - 32, 72, "counters in pairs: " + ", ".join(a), cap)


def coins(a, cap):
    """coins and bills: 25 10 5 1 $1 $5"""
    R = {"25": (27, "#d9dde2"), "10": (19, "#d9dde2"), "5": (23, "#d9dde2"), "1": (21, "#e5b48c")}; s, x = "", 6
    for t in a:
        if t[0] == "$":
            s += "<rect x='%d' y='10' width='92' height='44' rx='4' fill='#dcefe3' stroke='%s' stroke-width='2'/><text x='%d' y='39' text-anchor='middle' font-size='20' font-weight='700' fill='%s'>%s</text>" % (x, G, x + 46, G, t)
            x += 100
        else:
            r, c = R[t]
            s += "<circle cx='%d' cy='32' r='%d' fill='%s' stroke='%s' stroke-width='2'/><text x='%d' y='38' text-anchor='middle' font-size='16' font-weight='700' fill='%s'>%s¢</text>" % (x + r, r, c, INK, x + r, INK, t)
            x += 2 * r + 7
    return fig(s, x, 64, "money: " + ", ".join(t if t[0] == "$" else t + "¢" for t in a), cap)


def xy4(a, cap):
    """four quadrants: greatest number, then points as in !xy (A,-3,4 or -3,4 or -)"""
    top = int(a[0]); U = 130 / top; c = 144; X = lambda v: c + U * v; Y = lambda v: c - U * v; s = ""
    for i in range(-top, top + 1):
        s += "<path d='M%.1f 14V274M14 %.1fH274' stroke='%s' stroke-width='%s'/>" % (X(i), Y(i), "#d5d5d5" if i else INK, 1 if i else 2.4)
        if i and i % (1 if top <= 6 else 2) == 0:
            t = str(i).replace("-", "−")
            s += "<text x='%.1f' y='%.1f' text-anchor='middle' font-size='12' fill='%s'>%s</text><text x='%.1f' y='%.1f' text-anchor='end' font-size='12' fill='%s'>%s</text>" % (X(i), c + 16, INK, t, c - 6, Y(i) + 4, INK, t)
    P = []
    for t in a[1:]:
        q = t.split(","); P.append(None if t == "-" else (q[0] if len(q) == 3 else "", float(q[-2]), float(q[-1])))
    for i, p in enumerate(P):
        if p is None:
            s += "<path d='M%.1f %.1fL%.1f %.1f' stroke='%s' stroke-width='3'/>" % (X(P[i-1][1]), Y(P[i-1][2]), X(P[i+1][1]), Y(P[i+1][2]), O)
    for p in P:
        if p:
            s += "<circle cx='%.1f' cy='%.1f' r='6' fill='%s'/><text x='%.1f' y='%.1f' font-size='17' font-weight='700' fill='%s'>%s</text>" % (X(p[1]), Y(p[2]), G, X(p[1]) + 8, Y(p[2]) - 8, G, html.escape(p[0].replace("_", " ")))
    return fig(s, 288, 288, "coordinate plane with " + ", ".join("%s (%g, %g)" % p for p in P if p).replace("-", "−"), cap)


def ineq(a, cap):
    """solutions on a number line: from to sign number (0 10 >= 4), signs > < >= <= ; two ends: 5 9 >= 6.5 < 7.5"""
    lo, hi, op, v = int(a[0]), int(a[1]), a[2], float(a[3]); W = 560; x = lambda t: 40 + (W - 80) * (t - lo) / (hi - lo); r = op[0] == ">"
    s = "<path d='M14 40H%d' stroke='%s' stroke-width='2.5'/>" % (W - 14, INK)
    for i in range(lo, hi + 1):
        s += "<path d='M%.1f 33V47' stroke='%s' stroke-width='2'/><text x='%.1f' y='70' text-anchor='middle' font-size='17' fill='%s'>%s</text>" % (x(i), INK, x(i), INK, str(i).replace("-", "−"))
    if len(a) > 5:
        s += "<path d='M%.1f 40H%.1f' stroke='%s' stroke-width='6'/>" % (x(v), x(float(a[5])), G)
        for o, z in ((op, v), (a[4], float(a[5]))):
            s += "<circle cx='%.1f' cy='40' r='9' fill='%s' stroke='%s' stroke-width='3.5'/>" % (x(z), G if "=" in o else "#fff", G)
        return fig(s, W, 80, "number line: x %s %g and x %s %g" % (op, v, a[4], float(a[5])), cap)
    e = W - 12 if r else 12; d = -1 if r else 1
    s += "<path d='M%.1f 40H%d' stroke='%s' stroke-width='6'/><path d='M%d 40l%d -10v20z' fill='%s'/>" % (x(v), e + 6 * d, G, e, 16 * d, G)
    s += "<circle cx='%.1f' cy='40' r='9' fill='%s' stroke='%s' stroke-width='3.5'/>" % (x(v), G if "=" in op else "#fff", G)
    return fig(s, W, 80, "number line: x %s %g" % (op, v), cap)


def circle(a, cap):
    """circles with a radius (r5_cm) or a diameter (d12_m), all drawn the same size"""
    s = ""
    for i, t in enumerate(a):
        cx, lab = 84 + 170 * i, t[1:].replace("_", " "); x0 = cx - 70 if t[0] == "d" else cx
        s += "<circle cx='%d' cy='84' r='70' fill='#e8f3ec' stroke='%s' stroke-width='3'/><path d='M%d 84H%d' stroke='%s' stroke-width='3'/><circle cx='%d' cy='84' r='4.5' fill='%s'/>" % (cx, G, x0, cx + 70, O, cx, INK)
        s += "<text x='%d' y='74' text-anchor='middle' font-size='16' font-weight='700' fill='%s'>%s</text>" % ((x0 + cx + 70) // 2, INK, html.escape(lab))
    return fig(s, 170 * len(a), 168, "circle with " + ", ".join(("radius " if t[0] == "r" else "diameter ") + t[1:].replace("_", " ") for t in a), cap)


def sectors(a, cap):
    """a circle cut into n equal pieces, and the pieces side by side"""
    import math
    n = int(a[0]); R = 80; th = 2 * math.pi / n; s = ""
    w = 2 * R * math.sin(th / 2); h = R * math.cos(th / 2)
    for k in range(n):
        t0, t1 = k * th, (k + 1) * th; col = (G, O)[k % 2]
        s += "<path d='M90 90L%.1f %.1fA%d %d 0 0 1 %.1f %.1fZ' fill='%s' fill-opacity='.75' stroke='#fff' stroke-width='1'/>" % (90 + R * math.cos(t0), 90 + R * math.sin(t0), R, R, 90 + R * math.cos(t1), 90 + R * math.sin(t1), col)
        x = 215 + k * w / 2
        if k % 2 == 0:
            s += "<path d='M%.1f %.1fA%d %d 0 0 0 %.1f %.1fL%.1f %.1fZ' fill='%s' fill-opacity='.75' stroke='#fff' stroke-width='1'/>" % (x, 50 + h, R, R, x + w, 50 + h, x + w / 2, 50, col)
        else:
            s += "<path d='M%.1f 50A%d %d 0 0 1 %.1f 50L%.1f %.1fZ' fill='%s' fill-opacity='.75' stroke='#fff' stroke-width='1'/>" % (x, R, R, x + w, x + w / 2, 50 + h, col)
    W = 215 + (n + 1) * w / 2
    s += "<text x='%.1f' y='32' text-anchor='middle' font-size='16' font-weight='700' fill='%s'>half of the circumference</text><text x='%.1f' y='%.1f' font-size='16' font-weight='700' fill='%s'>r</text>" % (215 + (W - 215) / 2, INK, W + 8, 56 + h / 2, INK)
    return fig(s, W + 30, 172, "a circle cut into %d equal pieces, and the pieces put side by side in a row" % n, cap)


def cross(a, cap):
    """two crossing lines; the angle on the right, and labels: right top left bottom"""
    import math
    d = int(a[0]); L = a[1:] or ["%d°" % x for x in (d, 180 - d, d, 180 - d)]; s = ""
    for t in (-d / 2, d / 2):
        c, q = math.cos(math.radians(t)), math.sin(math.radians(t))
        s += "<path d='M%.1f %.1fL%.1f %.1f' stroke='%s' stroke-width='3' stroke-linecap='round'/>" % (170 - 140 * c, 100 + 140 * q, 170 + 140 * c, 100 - 140 * q, INK)
    for i, (x, y) in enumerate(((1, 0), (0, -1), (-1, 0), (0, 1))):
        g = d if i % 2 == 0 else 180 - d; r = min(100, 20 + 16 / math.sin(math.radians(g / 2)))
        s += "<text x='%.1f' y='%.1f' text-anchor='middle' font-size='17' font-weight='700' fill='%s'>%s</text>" % (170 + x * r, 106 + y * r, (G, O)[i % 2], html.escape(L[i].replace("_", " ")))
    return fig(s, 340, 200, "two crossing lines with the angles " + ", ".join(x.replace("_", " ") for x in L), cap)


def box(a, cap):
    """box plots: from, to, step, then Name:min,q1,median,q3,max ..."""
    lo, hi, st = map(float, a[:3]); T = a[3:]; X = 90; W = 420
    x = lambda v: X + W * (float(v) - lo) / (hi - lo); s = ""
    for i, t in enumerate(T):
        n, _, v = t.partition(":"); v = v.split(","); y = 34 + 54 * i; p = [x(k) for k in v]; col = (G, O)[i % 2]
        s += "<text x='4' y='%d' font-size='15' font-weight='700' fill='%s'>%s</text>" % (y + 5, INK, html.escape(n.replace("_", " ")))
        s += "<path d='M%.1f %dH%.1fM%.1f %dH%.1fM%.1f %dv20M%.1f %dv20' stroke='%s' stroke-width='2.5'/>" % (p[0], y, p[1], p[3], y, p[4], p[0], y - 10, p[4], y - 10, INK)
        s += "<rect x='%.1f' y='%d' width='%.1f' height='32' fill='%s' fill-opacity='.25' stroke='%s' stroke-width='2.5'/><path d='M%.1f %dv32' stroke='%s' stroke-width='4'/>" % (p[1], y - 16, p[3] - p[1], col, INK, p[2], y - 16, col)
    y = 34 + 54 * len(T); s += "<path d='M%d %dH%d' stroke='%s' stroke-width='2'/>" % (X, y, X + W, INK); v = lo
    while v <= hi + 1e-9:
        s += "<path d='M%.1f %dv8' stroke='%s' stroke-width='2'/><text x='%.1f' y='%d' text-anchor='middle' font-size='14' fill='%s'>%g</text>" % (x(v), y, INK, x(v), y + 24, INK, v); v += st
    return fig(s, X + W + 20, y + 32, "box plots: " + "; ".join("%s: minimum %s, Q1 %s, median %s, Q3 %s, maximum %s" % ((t.partition(":")[0].replace("_", " "),) + tuple(t.partition(":")[2].split(","))) for t in T), cap)


def para(a, cap):
    """two parallel lines and a line across: the angle, then eight labels (upper: right-top left-top left-bottom right-bottom, lower the same)"""
    import math
    d = int(a[0]); L = a[1:] or ["%d°" % x for x in (d, 180 - d, d, 180 - d)] * 2; s = ""
    dx = lambda y: 170 + (110 - y) / math.tan(math.radians(d))
    for y in (60, 160):
        s += "<path d='M20 %dH320' stroke='%s' stroke-width='3' stroke-linecap='round'/><path d='M296 %dl9 5-9 5' fill='none' stroke='%s' stroke-width='2.5'/>" % (y, INK, y - 5, INK)
    s += "<path d='M%.1f 212L%.1f 8' stroke='%s' stroke-width='3' stroke-linecap='round'/>" % (dx(212), dx(8), O)
    for i, y in enumerate((60, 160)):
        for k, m in enumerate((d / 2, 90 + d / 2, 180 + d / 2, 270 + d / 2)):
            g = d if k % 2 == 0 else 180 - d; r = 14 + 13 / math.sin(math.radians(g / 2))
            s += "<text x='%.1f' y='%.1f' text-anchor='middle' font-size='15' font-weight='700' fill='%s'>%s</text>" % (dx(y) + r * math.cos(math.radians(m)), y + 5 - r * math.sin(math.radians(m)), (G, O)[k % 2], html.escape(L[4 * i + k].replace("_", " ")))
    return fig(s, 340, 220, "two parallel lines and a line that crosses both, with the angles " + ", ".join(L), cap)


def pyth(a, cap):
    """a right triangle with the squares on its sides"""
    A, B = float(a[0]), float(a[1]); C = (A * A + B * B) ** .5; u = 260 / (A + B + max(A, B) + 1)
    lab = lambda v: "%g" % round(v * v, 2)
    # right angle at (0,0), leg A to the left (horizontal), leg B upward; y goes up
    P = {"a": [(0, 0), (-A, 0), (-A, -A), (0, -A)], "b": [(0, 0), (0, B), (B, B), (B, 0)], "c": [(0, B), (-A, 0), (-A - B, A), (-B, A + B)]}
    x0, y1 = A + B, A + B; X = lambda p: (10 + (p[0] + x0) * u, 10 + (y1 - p[1]) * u); s = ""
    for k, col, v in (("a", G, A), ("b", O, B), ("c", "#3b6ea5", C)):
        q = [X(p) for p in P[k]]; mx, my = sum(p[0] for p in q) / 4, sum(p[1] for p in q) / 4
        s += "<path d='M%s Z' fill='%s' fill-opacity='.22' stroke='%s' stroke-width='2.5'/><text x='%.1f' y='%.1f' text-anchor='middle' font-size='18' font-weight='700' fill='%s'>%s</text>" % ("L".join("%.1f %.1f" % p for p in q), col, col, mx, my + 6, INK, lab(v))
    q = [X(p) for p in ((0, 0), (-A, 0), (0, B))]
    s += "<path d='M%s Z' fill='#fff' stroke='%s' stroke-width='3'/><path d='M%.1f %.1fv-11h11' fill='none' stroke='%s' stroke-width='2'/>" % ("L".join("%.1f %.1f" % p for p in q), INK, q[0][0] - 11, q[0][1], INK)
    return fig(s, 20 + (A + B + B) * u, 20 + (A + B + A) * u, "a right triangle with squares on its sides: %s and %s on the short sides, %s on the long side" % (lab(A), lab(B), lab(C)), cap)


def fn(a, cap):
    """graphs of functions: x from, x to, y from, y to, x step, y step, then expressions (2*x^2-3, ~ in front = dashed, @0:4 = only this part,
    >x+1 / <x+1 = shade above / below), x=2 (dashed upright line) and points (3,5 or A,3,5; o,3,5 = open dot)"""
    import math
    val = lambda t: eval(t, {"__builtins__": {}}, {"pi": math.pi}) if re.match(r"[-\d.*/pi]+$", t) and "pi" in t else float(t)
    x0, x1, y0, y1, sx, sy = map(val, a[:6]); pi_ = "pi" in a[4]; W, H = 330, 290; l, t = 40, 12
    X = lambda v: l + (W - l - 14) * (v - x0) / (x1 - x0); Y = lambda v: t + (H - t - 26) * (y1 - v) / (y1 - y0)
    ax, ay = min(max(0, x0), x1), min(max(0, y0), y1); s = back = lab = ""; cols = [G, O, "#3a6ea5"]
    num = lambda v: ("{:,g}".format(round(v, 6))).replace("-", "−")
    def xnum(v):
        if not pi_: return num(v)
        from fractions import Fraction
        z = Fraction(v / math.pi).limit_denominator(24); n = abs(z.numerator)
        return "0" if not n else ("−" if z < 0 else "") + ("" if n == 1 else str(n)) + "π" + ("/%d" % z.denominator if z.denominator > 1 else "")
    env = {k: getattr(math, k) for k in ("sqrt", "sin", "cos", "tan", "exp", "pi", "e")}; env.update(abs=abs, ln=math.log, log=math.log10, cbrt=lambda v: math.copysign(abs(v) ** (1 / 3), v))
    if not all(re.match(r"[-+*/^().,\d\w=<>~@:;]+$", q) for q in a[6:]):
        raise ValueError("fn: %s" % a)
    i = math.ceil(x0 / sx)
    while i * sx <= x1 + 1e-9:
        v = i * sx; i += 1
        back += "<path d='M%.1f %.1fV%.1f' stroke='#dcdcdc'/>" % (X(v), Y(y1), Y(y0))
        if abs(v) > 1e-9 or x0 >= 0 and y0 >= 0:
            lab += "<text x='%.1f' y='%.1f' text-anchor='middle' font-size='12' fill='%s'>%s</text>" % (X(v), Y(ay) + 15, INK, xnum(v))
    i = math.ceil(y0 / sy)
    while i * sy <= y1 + 1e-9:
        v = i * sy; i += 1
        back += "<path d='M%.1f %.1fH%.1f' stroke='#dcdcdc'/>" % (X(x0), Y(v), X(x1))
        if abs(v) > 1e-9:
            lab += "<text x='%.1f' y='%.1f' text-anchor='end' font-size='12' fill='%s'>%s</text>" % (X(ax) - 5, Y(v) + 4, INK, num(v))
    k, dots, names = 0, "", []
    for q in a[6:]:
        if q.startswith("x="):
            s += "<path d='M%.1f %.1fV%.1f' stroke='#8a6a3a' stroke-width='2' stroke-dasharray='6 5'/>" % (X(val(q[2:])), Y(y1), Y(y0)); continue
        if "," in q:
            z = q.split(","); px, py = val(z[-2]), val(z[-1]); nm = z[0] if len(z) == 3 else ""
            dots += "<circle cx='%.1f' cy='%.1f' r='5.5' fill='%s' stroke='%s' stroke-width='2.5'/>" % (X(px), Y(py), "#fff" if nm == "o" else INK, INK)
            if nm and nm != "o":
                dots += "<text x='%.1f' y='%.1f' font-size='16' font-weight='700' fill='%s'>%s</text>" % (X(px) + (-6 if nm[0] == "^" else 9), Y(py) + (22 if nm[0] == "." else -12 if nm[0] == "^" else -8), INK, html.escape(nm.lstrip(".^").replace("_", " ")))
            names.append("(%g, %g)" % (px, py)); continue
        q0, _, dom = q.partition("@"); d0, d1 = map(val, dom.split(":")) if dom else (x0, x1)
        if q0.lstrip("~")[:2] in ("r:", "c:"):                 # polar curve, or x(t);y(t)
            f = [compile(z.replace("^", "**"), "fn", "eval") for z in q0.lstrip("~")[2:].split(";")]; run = []
            for j in range(361):
                e = dict(env, t=d0 + (d1 - d0) * j / 360); v = [eval(z, {"__builtins__": {}}, e) for z in f]
                run.append((X(v[0] * math.cos(e["t"])), Y(v[0] * math.sin(e["t"]))) if len(v) == 1 else (X(v[0]), Y(v[1])))
            s += "<path d='M%s' fill='none' stroke='%s' stroke-width='3'%s/>" % ("L".join("%.1f %.1f" % u for u in run[::3]), cols[s.count("stroke-width='3'") % 3], " stroke-dasharray='8 6'" if q0[0] == "~" else "")
            names.append(("r = " + q0.lstrip("~")[2:].replace("*", "").replace("t", "θ")) if len(f) == 1 else "a curve"); continue
        mode = q0[0] if q0[0] in "<>~" else ""; code = compile(q0.lstrip("<>~").replace("^", "**"), "fn", "eval"); pts, run = [], []
        for j in range(241):
            v = d0 + (d1 - d0) * j / 240
            try:
                y = eval(code, {"__builtins__": {}}, dict(env, x=v)); y = None if isinstance(y, complex) else y
            except (ValueError, ZeroDivisionError, OverflowError):
                y = None
            if mode in ("<", ">") and mode:
                run.append((X(v), Y(min(max(y, y0), y1)))); continue
            if y is None or not y0 - 1e-6 <= y <= y1 + 1e-6:
                if run: pts.append(run)
                run = []
            else:
                run.append((X(v), Y(y)))
        if run: pts.append(run)
        if mode in ("<", ">") and mode:
            e = Y(y1 if mode == ">" else y0); r = pts[0][::4] + pts[0][-1:]
            back += "<path d='M%.1f %.1f%sL%.1f %.1fZ' fill='%s' fill-opacity='.18'/>" % (r[0][0], e, "".join("L%.1f %.1f" % u for u in r), r[-1][0], e, [G, O][k % 2]); k += 1; continue
        c = cols[sum("stroke-width='3'" in u for u in s.split("<path")) % 3]
        for r in pts:
            if len(r) > 1:
                straight = all(abs((u[1] - r[0][1]) * (r[-1][0] - r[0][0]) - (r[-1][1] - r[0][1]) * (u[0] - r[0][0])) < 5 for u in r)
                r = [r[0], r[-1]] if straight else r[::3] + ([r[-1]] if (len(r) - 1) % 3 else [])
                s += "<path d='M%s' fill='none' stroke='%s' stroke-width='3'%s/>" % ("L".join("%.1f %.1f" % u for u in r), c, " stroke-dasharray='8 6'" if mode else "")
        names.append("y = " + q0.lstrip("~").replace("*", "").replace("-", "−"))
    s = back + "<path d='M%.1f %.1fV%.1fM%.1f %.1fH%.1f' stroke='%s' stroke-width='2.2'/>" % (X(ax), Y(y1), Y(y0), X(x0), Y(ay), X(x1), INK) + s + lab + dots
    return fig(s, W, H, "graph with " + ", ".join(names).replace("-", "−"), cap)


def bell(a, cap):
    """bell curve: mean, standard deviation, then from:to (in values) = the shaded part (use - for no end), then labels under the marks are automatic"""
    import math
    m, sd = float(a[0]), float(a[1]); W, H = 340, 190; X = lambda z: 170 + 46 * z; Y = lambda z: 150 - 128 * math.exp(-z * z / 2); s = ""
    for t in a[2:]:
        u, v = t.split(":"); u = -3.4 if u == "-" else (float(u) - m) / sd; v = 3.4 if v == "-" else (float(v) - m) / sd
        P = [u + (v - u) * j / 30 for j in range(31)]
        s += "<path d='M%.1f 150%sL%.1f 150Z' fill='#f0c98c'/>" % (X(u), "".join("L%.1f %.1f" % (X(z), Y(z)) for z in P), X(v))
    s += "<path d='M%s' fill='none' stroke='%s' stroke-width='3'/><path d='M10 150H330' stroke='%s' stroke-width='2.4'/>" % ("L".join("%.1f %.1f" % (X(z / 10), Y(z / 10)) for z in range(-34, 35, 2)), G, INK)
    for z in range(-3, 4):
        s += "<path d='M%d %.1fV155' stroke='%s' stroke-width='1.4'%s/><text x='%d' y='172' text-anchor='middle' font-size='14' font-weight='700' fill='%s'>%s</text>" % (X(z), Y(z), INK, "" if z == 0 else " stroke-dasharray='4 4'", X(z), INK, "{:,g}".format(round(m + z * sd, 4)).replace("-", "−"))
    return fig(s, W, H - 10, "bell curve with the mean %g and the standard deviation %g" % (m, sd), cap)


def mul(a, cap):
    """multiplication grid with letters: top parts / side parts / the products row by row, e.g. x 5 / x -2 / x^2 5x -2x -10"""
    top, side, cell = [q.split() for q in " ".join(a).split("/")]
    if len(cell) != len(top) * len(side):
        raise ValueError("mul: %s" % a)
    tx = lambda q: re.sub(r"\^(\d+|[A-Za-z])", r"<tspan dy='-6' font-size='12'>\1</tspan><tspan dy='6'>&#8203;</tspan>", html.escape(q.replace("-", "−")))
    w, h = 84, 52; s = ""
    for j, q in enumerate(top):
        s += "<text x='%d' y='24' text-anchor='middle' font-size='18' font-weight='700' fill='%s'>%s</text>" % (52 + w * j + w / 2, O, tx(q))
    for i, q in enumerate(side):
        s += "<text x='26' y='%d' text-anchor='middle' font-size='18' font-weight='700' fill='%s'>%s</text>" % (36 + h * i + h / 2 + 6, O, tx(q))
        for j in range(len(top)):
            s += "<rect x='%d' y='%d' width='%d' height='%d' fill='#eef6f1' stroke='%s' stroke-width='2'/><text x='%d' y='%d' text-anchor='middle' font-size='18' fill='%s'>%s</text>" % (
                52 + w * j, 36 + h * i, w, h, G, 52 + w * j + w / 2, 36 + h * i + h / 2 + 6, INK, tx(cell[i * len(top) + j]))
    return fig(s, 56 + w * len(top), 40 + h * len(side), "multiplication grid: %s times %s" % (" ".join(top), " ".join(side)), cap)


def geo(a, cap):
    """free drawing with named points (one letter): A=0,0 point (-A=0,0 without a name)  AB segment  ~AB dashed  AB>  ray  AB<> line  AB>> arrow (vector)
    AB:7_cm length  AB*2 tick marks  [ABC] filled shape  <ABC:40° angle at B (a square for 90 degrees)  (O:3 circle  )OAB:80° arc from A to B"""
    import math
    P, show, todo = {}, [], []
    for t in a:
        m = re.match(r"(-?)(\w)=(-?[\d.]+),(-?[\d.]+)$", t)
        if m:
            P[m.group(2)] = (float(m.group(3)), float(m.group(4)))
            if not m.group(1): show.append(m.group(2))
        else:
            todo.append(t)
    xs, ys = [p[0] for p in P.values()], [p[1] for p in P.values()]
    for t in todo:
        if t[0] == "(":
            o, r = P[t[1]], float(t.split(":")[1]); xs += [o[0] - r, o[0] + r]; ys += [o[1] - r, o[1] + r]
    w, h = max(xs) - min(xs) or 1, max(ys) - min(ys) or 1; U = min(268 / w, 206 / h); m = 32
    X = lambda q: m + U * (q[0] - min(xs)); Y = lambda q: m - 4 + U * (max(ys) - q[1]); C = (sum(p[0] for p in P.values()) / len(P), sum(p[1] for p in P.values()) / len(P))
    lab = lambda x, y, t, c=INK, z=15: "<text x='%.1f' y='%.1f' text-anchor='middle' font-size='%d' font-weight='700' fill='%s'>%s</text>" % (x, y + 5, z, c, html.escape(t.replace("_", " ").replace("-", "−")))
    back = s = top = ""; words_ = []
    for t in todo:
        q, _, tx = t.partition(":")
        if tx: words_.append(tx.replace("_", " "))
        if q[0] == "[":
            back += "<path d='M%sZ' fill='#dcefe3'/>" % "L".join("%.1f %.1f" % (X(P[c]), Y(P[c])) for c in q[1:-1])
        elif q[0] == "(":
            back += "<circle cx='%.1f' cy='%.1f' r='%.1f' fill='%s' stroke='%s' stroke-width='2.6'/>" % (X(P[q[1]]), Y(P[q[1]]), U * float(tx), "none" if back else "#f1f7f3", G); words_.pop()
        elif q[0] == ")":
            o, u, v = (P[c] for c in q[1:4]); r = math.dist(o, u) * U; g0, g1 = (math.atan2(z[1] - o[1], z[0] - o[0]) for z in (u, v)); d = (g1 - g0) % (2 * math.pi)
            s += "<path d='M%.1f %.1fA%.1f %.1f 0 %d 0 %.1f %.1f' fill='none' stroke='%s' stroke-width='5'/>" % (X(u), Y(u), r, r, d > math.pi, X(v), Y(v), O)
            if tx: top += lab(X(o) + (r + 21) * math.cos(g0 + d / 2), Y(o) - (r + 16) * math.sin(g0 + d / 2), tx, "#a8641a")
        elif q[0] == "<":
            u, b, v = (P[c] for c in q[1:4]); g0, g1 = (math.atan2(z[1] - b[1], z[0] - b[0]) for z in (u, v)); d = (g1 - g0) % (2 * math.pi)
            if d > math.pi: g0, d = g1, 2 * math.pi - d
            r = 26 if d > .6 else 38; pt = lambda g, k: (X(b) + k * math.cos(g), Y(b) - k * math.sin(g))
            if abs(d - math.pi / 2) < .005 and tx in ("", "90°"):
                s += "<path d='M%.1f %.1fL%.1f %.1fL%.1f %.1f' fill='none' stroke='%s' stroke-width='2'/>" % (pt(g0, 13) + pt(g0 + d / 2, 13 * 2 ** .5) + pt(g1 if d == (g1 - g0) % (2 * math.pi) else g0 + d, 13) + (INK,)); continue
            s += "<path d='M%.1f %.1fA%d %d 0 0 0 %.1f %.1f' fill='none' stroke='%s' stroke-width='2.6'/>" % (pt(g0, r) + (r, r) + pt(g0 + d, r) + (O,))
            if tx: x, y = pt(g0 + d / 2, r + (17 if d > .6 else 20) + 3 * max(0, len(tx) - 3)); top += lab(x, y, tx, "#a8641a")
        else:
            dash = q[0] == "~"; q = q.lstrip("~"); u, v = P[q[0]], P[q[1]]; e = q[2:]; x0, y0, x1, y1 = X(u), Y(u), X(v), Y(v); L = math.hypot(x1 - x0, y1 - y0); dx, dy = (x1 - x0) / L, (y1 - y0) / L; ar = ""
            head = lambda x, y, k: "<path d='M%.1f %.1fL%.1f %.1fL%.1f %.1f' fill='none' stroke='%s' stroke-width='2.4'/>" % (x - k * 9 * dx - 5 * dy, y - k * 9 * dy + 5 * dx, x, y, x - k * 9 * dx + 5 * dy, y - k * 9 * dy - 5 * dx, INK)
            if ">>" in e: ar += head(x1, y1, 1)
            elif ">" in e: x1 += 24 * dx; y1 += 24 * dy; ar += head(x1, y1, 1)
            if "<" in e: x0 -= 24 * dx; y0 -= 24 * dy; ar += head(x0, y0, -1)
            s += "<path d='M%.1f %.1fL%.1f %.1f' stroke='%s' stroke-width='2.8' stroke-linecap='round'%s/>%s" % (x0, y0, x1, y1, O if dash else INK, " stroke-dasharray='7 6'" if dash else "", ar)
            mx, my = (X(u) + X(v)) / 2, (Y(u) + Y(v)) / 2
            if "*" in e:
                n = int(e.split("*")[1])
                for k in range(n):
                    z = 6 * (k - (n - 1) / 2); s += "<path d='M%.1f %.1fL%.1f %.1f' stroke='%s' stroke-width='2.4'/>" % (mx + z * dx - 7 * dy, my + z * dy + 7 * dx, mx + z * dx + 7 * dy, my + z * dy - 7 * dx, G)
            if tx:
                nx, ny = -dy, dx
                if nx * (mx - X(C)) + ny * (my - Y(C)) < -1e-6 or (abs(nx * (mx - X(C)) + ny * (my - Y(C))) <= 1e-6 and ny > 0): nx, ny = -nx, -ny
                top += lab(mx + nx * (13 + 4 * len(tx) * abs(nx)), my + ny * 15, tx, G)
    segs, texts = [(X(P[q[0]]), Y(P[q[0]]), X(P[q[1]]), Y(P[q[1]])) for q in (t.partition(":")[0].lstrip("~") for t in todo) if q[0] not in "[()<"], [tuple(map(float, z)) for z in re.findall(r"<text x='([\d.]+)' y='([\d.]+)'", top)]
    texts += [(X(P[q[2]]) + 14 * math.cos(z), Y(P[q[2]]) + 5 - 14 * math.sin(z)) for q in (t for t in todo if t[0] == "<") for z in [math.atan2(sum(math.sin(w) for w in ww), sum(math.cos(w) for w in ww)) for ww in [[math.atan2(P[c][1] - P[q[2]][1], P[c][0] - P[q[2]][0]) for c in (q[1], q[3])]]]]
    rings = [(X(P[t[1]]), Y(P[t[1]]), U * float(t.split(":")[1])) for t in todo if t[0] == "("]
    def gap(px, py, g):
        x0, y0, x1, y1 = g; L = (x1 - x0) ** 2 + (y1 - y0) ** 2 or 1; k = max(-.1, min(1.1, ((px - x0) * (x1 - x0) + (py - y0) * (y1 - y0)) / L)); return math.hypot(px - x0 - k * (x1 - x0), py - y0 - k * (y1 - y0))
    for n in show:
        x, y = X(P[n]), Y(P[n]); vx, vy = x - X(C), y - Y(C); k = math.hypot(vx, vy) or 1
        if max(ys) == min(ys): vx, vy, k = 0, -1, 1
        def score(d):
            a0, b0 = x + 17 * math.cos(d), y + 17 * math.sin(d)
            return min([13] + [gap(a0, b0, g) for g in segs] + [.6 * math.hypot(a0 - u, b0 + 5 - v) for u, v in texts] + [abs(math.hypot(a0 - u, b0 - v) - r) for u, v, r in rings]) + 3 * (math.cos(d) * vx + math.sin(d) * vy) / k
        d = max((math.pi * z / 12 for z in range(24)), key=score); a0, b0 = x + 17 * math.cos(d), y + 17 * math.sin(d); texts.append((a0, b0 + 5))
        top += "<circle cx='%.1f' cy='%.1f' r='4' fill='%s'/>" % (x, y, INK) + lab(a0, b0, n, INK, 17)
    ex = [(float(x), int(z) * .32 * len(html.unescape(q))) for x, z, q in re.findall(r"<text x='([\d.-]+)' [^>]*font-size='(\d+)'[^>]*>([^<]*)", top)]   # no label may be cut off
    lo, W = min([0] + [x - k - 2 for x, k in ex]), max([2 * m + U * w] + [x + k + 2 for x, k in ex])
    body = back + s + top if lo == 0 else "<g transform='translate(%.1f 0)'>%s</g>" % (-lo, back + s + top)
    return fig(body, W - lo, 2 * m - 4 + U * h, "drawing with the points " + ", ".join(show) + (" and the labels " + ", ".join(words_) if words_ else ""), cap)


FIG = {"geo": geo, "bell": bell, "fn": fn, "mul": mul, "para": para, "pyth": pyth, "circle": circle, "sectors": sectors, "cross": cross, "box": box, "xy4": xy4, "ineq": ineq, "ten": ten, "blocks": blocks, "pairs": pairs, "coins": coins, "xy": xy, "over": over, "cubes": cubes, "angle": angle, "area": area, "hund": hund, "array": array, "line": line, "bars": bars, "clock": clock, "jumps": jumps, "grid": grid, "ruler": ruler,
       "plot": plot, "graph": graph, "poly": poly, "strip": strip}


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import guide_sci   # !pics !flow !cycle !draw: pictures for science
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_sci.FIG.items()})
import guide_map   # !usa !map !time: maps and timelines for social studies
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_map.FIG.items()})
import guide_cs    # ``` programs, !robot !bits !cells !pixel !chart !tree !net !gate: computer science
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_cs.FIG.items()})
import guide_uk
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_uk.FIG.items()})
import guide_au
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_au.FIG.items()})
import guide_ca
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_ca.FIG.items()})
import guide_nz
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_nz.FIG.items()})
import guide_ie
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_ie.FIG.items()})
import guide_sg
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_sg.FIG.items()})
import guide_in
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_in.FIG.items()})
import guide_ph
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_ph.FIG.items()})
import guide_eu, guide_th, guide_tr, guide_nl, guide_pl, guide_se, guide_no, guide_dk, guide_ch, guide_at
FIG_CH = {**guide_ch.FIG, **guide_at.FIG}; FIG_TR = guide_tr.FIG; FIG_NL = guide_nl.FIG; FIG_PL = guide_pl.FIG; FIG_SE = guide_se.FIG; FIG_NO = guide_no.FIG; FIG_DK = guide_dk.FIG
import guide_fr, guide_es, guide_br, guide_it
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_it.FIG.items()})
import guide_ar
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_ar.FIG.items()})
import guide_mx
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_mx.FIG.items()})
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_es.FIG.items()})
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_br.FIG.items()})
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_fr.FIG.items()})
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_eu.FIG.items()})
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_th.FIG.items()})
assert not set(FIG_TR) & set(FIG), set(FIG_TR) & set(FIG)
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in FIG_TR.items()})
assert not set(FIG_NL) & set(FIG), set(FIG_NL) & set(FIG)
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in FIG_NL.items()})
assert not set(FIG_PL) & set(FIG), set(FIG_PL) & set(FIG)
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in FIG_PL.items()})
assert not set(FIG_SE) & set(FIG), set(FIG_SE) & set(FIG)
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in FIG_SE.items()})
assert not set(FIG_NO) & set(FIG), set(FIG_NO) & set(FIG)
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in FIG_NO.items()})
assert not set(FIG_DK) & set(FIG), set(FIG_DK) & set(FIG)
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in FIG_DK.items()})
assert not set(FIG_CH) & set(FIG), set(FIG_CH) & set(FIG)
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in FIG_CH.items()})
import guide_id
import guide_vn
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_id.FIG.items()})
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_vn.FIG.items()})
import guide_kr
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_kr.FIG.items()})
import guide_za
FIG.update({k: (lambda a, cap, f=f: f(a, cap, fig)) for k, f in guide_za.FIG.items()})
import guide_ela   # !mark !steps and "> " text boxes for language
FIG.update({k: (lambda a, cap, f=f: f(a, cap, inline)) for k, f in guide_ela.FIG.items()})


def split_steps(l):
    """ "1. a 2. b 3. c" on one line -> one line per step """
    if not re.match(r"1\. .*\s2\. .*\s3\. ", l): return [l]
    r, n = [], 2
    while True:
        m = re.search(r"\s+%d\. " % n, l)
        if not m: return r + [l]
        r.append(l[:m.start()]); l = l[m.start():].strip(); n += 1


def render(src):
    out, L, i = [], [y for x in src.replace("\r", "").replace("<!--wrong-->", "").replace("\\|", "\x01").split("\n") for y in split_steps(x)], 0
    if L and L[0].strip() == "!replace":
        i = 1
    while i < len(L):
        t = L[i].strip()
        if not t:
            i += 1; continue
        m = re.match(r"(#{2,3}) (.+)", t)
        if m:
            n = len(m.group(1)); out.append("<h%d>%s</h%d>" % (n, inline(m.group(2)), n)); i += 1; continue
        if t.startswith("```"):   # a program
            x = []; i += 1
            while L[i].strip() != "```":
                x.append(L[i].rstrip().replace("\x01", "|")); i += 1
            out.append(guide_cs.fence(t[3:].strip(), x, fig)); i += 1; continue
        if t.startswith(":::"):
            x = ["<div class='sn-ex'><span class='sn-ex-t'>%s</span>" % inline(t[3:].strip())]; i += 1
            while L[i].strip() != ":::":
                u = L[i].strip(); i += 1
                if u.startswith("```"):
                    y = []
                    while L[i].strip() != "```":
                        y.append(L[i].rstrip()); i += 1
                    i += 1; x.append(guide_cs.fence(u[3:].strip(), y, fig)); continue
                if u:
                    k = {"?": "q", "=": "a"}.get(u[0] if u[1:2] == " " else "", "s")
                    x.append("<p class='sn-ex-%s'>%s</p>" % (k, inline(u[2:] if k != "s" else u)))
            out.append("".join(x) + "</div>"); i += 1; continue
        if t.startswith("!"):
            a, _, cap = t[1:].replace("||", "\1", 1 if t.startswith("!model") else 0).partition("|"); a = a.replace("\1", "||").split()
            out.append(FIG[a[0]](a[1:], cap.strip())); i += 1; continue
        if t.startswith("> "):   # a text to read; "> # Title"
            x = []
            while i < len(L) and L[i].strip().startswith(">"):
                u = L[i].strip()[1:].strip(); i += 1
                if u:
                    x.append("<p class='t'>%s</p>" % inline(u[2:]) if u.startswith("# ") else "<p>%s</p>" % inline(u))
            out.append("<div class='g-tx'>%s</div>" % "".join(x).replace(" /</p><p>", "<br>")); continue   # " /" at the end: the next line follows closely (poems)
        if re.match(r"\|(\s|$)", t):   # "| a | b |" ("|x| = 3" is text)
            rows = []
            while i < len(L) and re.match(r"\|(\s|$)", L[i].strip()):
                rows.append([inline(c.strip()) for c in L[i].strip().strip("|").split("|")]); i += 1
            if len({len(r) for r in rows}) != 1:
                raise ValueError("table rows of different length: %s" % rows[0])
            out.append("<div class='sn-tw'><table class='sn-table%s'>%s<tbody>%s</tbody></table></div>" % (
                " sn-sm" if len(rows[0]) <= 3 or max(sum(len(re.sub(r'<[^>]+>', '', c)) for c in r) for r in rows) <= 34 else "",
                "<thead><tr>%s</tr></thead>" % "".join("<th>%s</th>" % re.sub(r"</?b>", "", c) for c in rows[0]) if any(rows[0]) else "",   # "| | |" as the first row = no header
                "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows[1:])))
            continue
        for rx, a, b in ((r"- (.+)", "<ul class='sn-ul'>", "</ul>"), (r"\d+\. (.+)", "<ol class='sn-steps'>", "</ol>")):
            if re.match(rx, t):
                it = []
                while i < len(L) and re.match(rx, L[i].strip()):
                    it.append("<li>%s</li>" % inline(re.match(rx, L[i].strip()).group(1))); i += 1
                out.append(a + "".join(it) + b); break
        else:
            p = [t]; i += 1
            while i < len(L) and L[i].strip() and not re.match(r"[#!]|```|\|\s|> |:::|- |\d+\. ", L[i].strip()):
                p.append(L[i].strip()); i += 1
            out.append("<p>%s</p>" % inline(" ".join(p)))
    # small table of contents: links to the ## headings
    heads = [x for x in out if x.startswith("<h2>")]
    toc, k = [], 0
    for j, x in enumerate(out):
        if x.startswith("<h2>"):
            k += 1; out[j] = "<h2 id='g%d'>" % k + x[4:]; toc.append("<li><a href='#g%d'>%s</a></li>" % (k, x[4:-5]))
    return (("<nav class='sn-toc'><ol>%s</ol></nav>" % "".join(toc) if len(heads) > 2 else "") + "".join(out)).replace("\x01", "|")


def path_of(unit_json):
    return unit_json[:-5] + EXT


def apply(u, unit_json):
    """the unit as it goes to the DB: lesson + guide"""
    p = path_of(unit_json)
    if os.path.exists(p):
        src = open(p, encoding="utf-8").read()
        h = guide_au.tidy(render(src), u.get("country")) if u.get("country", "")[:3] in ("au", "ca-", "nz", "sg") else guide_za.tidy(render(src)) if u.get("country") == "za" else guide_mx.tidy(render(src)) if u.get("country") == "mx" else guide_kr.tidy(render(src)) if u.get("country") == "kr" else guide_th.tidy(render(src)) if u.get("country") == "th" else guide_eu.tidy(render(src), u["country"], u.get("grade", "")) if u.get("country", "") + "/" in guide_eu.EU else render(src)
        u["body_html"] = h if src.startswith("!replace") else u.get("body_html", "") + h
    return u


# ---------------------------------------------------------------- checks
def words(s):
    return re.findall(r"\w+", re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", s, flags=re.S)).lower())


def shingle(w, n=8):
    return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}


NUM = r"(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?"
TERM = r"\(*(?:(?:\d+ )?\{\d+/\d+\}|%s(?! \{\d))\)*" % NUM
CHAIN = re.compile(r"(?!(?<=\d )\{)(?<![\w.,/{−])(?<![×÷+−=<>☐?] )(?<![×÷+−=<>☐?] \()%s(?: [×÷+−=<>] %s)+(?: R \d+)?(?! ?[×÷+−]| [=<>])(?![\w/%%…]|\.\d|,\d)" % (TERM, TERM))


def value(e):
    from fractions import Fraction
    e = re.sub(r"(\d+) \{(\d+)/(\d+)\}", r"(F(\1)+F(\2,\3))", e)
    e = re.sub(r"\{(\d+)/(\d+)\}", r"F(\1,\2)", e)
    e = re.sub(r"(?<![\w(,.])(?:%s)(?![\w,.]|\))|(?<=\()(?:%s)(?= )|(?<= )(?:%s)(?=\))" % (NUM, NUM, NUM), lambda m: "F('%s')" % m.group(0).replace(",", ""), e)
    return eval(e.replace("×", "*").replace("÷", "/").replace("−", "-"), {"__builtins__": {}, "F": Fraction})


def sums(src):
    """wrong calculations: 6 × 7 = 43, {1/2} + {1/4} = {2/6}, 2 {1/3} > 2 {1/2}, 47 ÷ 6 = 7 R 4"""
    bad = []
    src = re.sub(r"(?ms)^\s*```.*?^\s*```", "", src); src = re.sub(r"`[^`\n]*`", "☐", src); src = re.sub(r"(?m)^!(?:chart|net|tree|cells) .*", "", src)
    src = re.sub(r"(?m)^!ineq [^|\n]*", "", src)
    src = re.sub(r"\[\[[^\]]*\]\]|⟨[^⟩]*⟩", "☐", src)
    src = re.sub(r"\{[^{}]*//[^{}]*\}", "☐", src)
    src = re.sub(r"\([^()]*\)\^\d+|√\([^()]*\)|\b(?:log|ln)(?:[₀-₉]+|_\w)? (?:\([^()]*\)|\{[^{}]*\}|[^\s()]*[^\s().,:])", "☐", src)
    src = re.sub(r"(?<!\d)\d+:\d+(?: = \d+:\d+)+", lambda m: re.sub(r"(\d+):(\d+)", r"{\1/\2}", m.group(0)), src)   # ratios
    def root(m):
        k = 2 if m.group(1) == "√" else 3; n = round(float(m.group(2).replace(",", "")) * 10 ** (2 * k)); r = round(n ** (1 / k))
        return ("%.2f" % (r / 100)).rstrip("0").rstrip(".") if r ** k == n else "☐"
    src = re.sub(r"([√∛])((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)", root, re.sub(r"[√∛]\{[^}]*\}", "☐", src))
    src = re.sub(r"[A-Za-zπ]\^\d+", "x", src)
    src = re.sub(r"\^\((−?\d+)\)", r"^\1", src)
    src = re.sub(r"(?<![\d.])(\d+)\^−(\d+)", lambda m: "{1/%d}" % int(m.group(1)) ** int(m.group(2)), src)
    src = re.sub(r"(\d+)\^(\d+)", lambda m: str(int(m.group(1)) ** int(m.group(2))), src)
    for m in CHAIN.finditer(src.replace("**", "").replace("$", "")):
        c = m.group(0)
        try:
            r = re.match(r"(%s) ÷ (\d+) = (%s) R (\d+)$" % (NUM, NUM), c)
            if r:
                n, d, q, k = (int(x.replace(",", "")) for x in r.groups())
                if n != d * q + k or k >= d:
                    bad.append(c)
                continue
            if " R " in c:
                continue
            p = re.split(r" ([=<>]) ", c)
            if any(p[i].count("(") != p[i].count(")") for i in range(0, len(p), 2)):
                continue
            if len(p) < 3:
                continue
            v = [value(x) for x in p[::2]]
            if any(not {"=": x == y, "<": x < y, ">": x > y}[o] for x, y, o in zip(v, v[1:], p[1::2])):
                bad.append(c)
        except Exception as e:
            bad.append("%s (cannot be read: %s)" % (c, e))
    return bad


def check():
    errs, seen = [], {}
    fs = sorted(glob.glob(os.path.join(CONTENT, os.environ.get("GUIDE_CC", ""), "**", "*" + EXT), recursive=True))      # GUIDE_CC=no: one country only (quick)
    for f in fs:
        rel = os.path.relpath(f, CONTENT); j = f[:-len(EXT)] + ".json"
        if not os.path.exists(j):
            errs.append("%s: no unit with this name" % rel); continue
        src = open(f, encoding="utf-8").read()
        if re.search(r"(?m)^\|[ :|-]*-{3}[ :|-]*\|\s*$", src):
            errs.append("%s: a |---| line shows as a row (the first line is the heading, no line under it)" % rel)
        if rel.startswith(("au/", "ca-", "nz/", "sg/")):
            src = guide_au.join(src)
        if rel.startswith("za/"):
            src = guide_za.join(src)
        if rel.startswith("mx/"):
            src = guide_mx.join(src)
        if rel.startswith("kr/"):
            src = "\n".join(l if l[:1] == "!" else re.sub(r"(?<=\d)(?=[가-힣])", " ", l) for l in src.split("\n"))
        if rel.startswith("th/"):
            src = guide_th.join(src)
        if rel.startswith(guide_eu.EU):
            src = guide_eu.join(guide_br.join(src) if rel[:3] in ("br/", "ar/", "id/", "tr/", "nl/", "dk/") else src)
        try:
            h = render(src)
        except Exception as e:
            errs.append("%s: %s" % (rel, e)); continue
        if rel.startswith(("uk/", "ie/", "au/", "nz/", "sg/", "za/")):
            for x in set(re.findall(r"\b(?:colors?|centers?|meters|liters?|math|gray|mom|dimes?|nickels|cookies?|candy|sidewalk|favorite|dollars?|graders?|kindergarten|recess|faucet|eraser)\b", re.sub(r"<svg.*?</svg>|<[^>]*>", " ", h, flags=re.S), re.I)):
                if x != "Gray" and not (rel[:3] == "za/" and x == "Mom") and not (rel.startswith("sg/computer-science/") and x.lower() in ("cookie", "cookies", "math", "center")) and not (rel[:3] == "sg/" and x.lower() == "eraser") and not (rel[:3] in ("au/", "nz/", "sg/", "za/") and x.lower() in ("dollar", "dollars", "recess")) and not ("/spanish/" in rel and x in ("color", "dime")) and not ("/computing/" in rel and x.lower() in ("cookie", "cookies")) and not (re.search("html|web", rel) and x in ("color", "center")):    # a surname (Stephen Gray); web cookies
                    errs.append("%s: American word: %s" % (rel, x))
        w = words(h) if rel[:3] != "th/" else list(guide_th.MARK.sub("", "".join(re.findall(r"[^\W_]|[ก-๛]", re.sub(r"<svg.*?</svg>|<[^>]+>", " ", h, flags=re.S)))))      # Thai: letters
        if rel.startswith("kr/"):      # Korean: count the letters
            if len("".join(w)) < (560 if re.search("/(?:kindergarten|grade-[12])/", rel) else 740 if re.search("/grade-[3-6]/", rel) else 900): errs.append("%s: only %d letters" % (rel, len("".join(w))))
        elif rel[:3] == "th/":
            if len(w) < (900 if re.search("/prathom-", rel) else 930): errs.append("%s: only %d letters" % (rel, len(w)))
        elif len(w) < MIN_WORDS and len(re.sub(r"\s", "", " ".join(w))) < (1000 if re.match("at/[^/]+/schulstufe-[12]/|ch/[^/]+/(?:kindergarten|klasse-[12])/|dk/[^/]+/[0-3]-klasse/|no/[^/]+/[1-3]-trinn/|id/[^/]+/(?:tk|kelas-[12])/|tr/[^/]+/(?:okul-oncesi|[12]-sinif)/|vn/[^/]+/lop-[1-3]/|nl/[^/]+/groep-(?:1-2|3)/|pl/[^/]+/klasa-[12]/|se/[^/]+/(?:forskoleklass|arskurs-[123])/", rel) else 1200):
            errs.append("%s: only %d words" % (rel, len(w)))
        # "(wrong)" on the line, or <!--wrong--> (not shown), marks a mistake that is shown on purpose
        # inline code, remainders (17 MOD 5 = 2) and binary numbers are not checked as sums
        num = lambda x: re.sub(r"\b[01]{4,}\b", "x", re.sub(r"[\w.]+ (?:MOD|DIV|mod|//|%) [\w.]+", "x", re.sub(r"`[^`]*`", "x", re.sub(r"[′″]\(", "y(", x))))
        # mixed numbers 1{3/5} are read as {8/5}; 11 ÷ 4 = 2 r 3 is checked as 2 × 4 + 3 = 11
        mixed = lambda x: re.sub(r"(?<![\d/.,}])(\d+)\{(\d+)/(\d+)\}", lambda m: "{%d/%s}" % (int(m[1]) * int(m[3]) + int(m[2]), m[3]), x)
        rem = lambda x: re.sub(r"([\d,]+) ÷ (\d+) = ([\d,]+) r (\d+)", r"\3 × \2 + \4 = \1", x)
        # ratios (24 : 36 = 2 : 3), "48% of 25 = 12" and rounded decimals (0.333...) are not checked
        skip = lambda x: re.sub(r"[\d.]+\.\.\.", "x", re.sub(r"% of (?:[£$€]?[\d,.]+|a \w+)", "x", re.sub(r"\S+(?: : \S+)+", "x", x)))
        for b in sums("\n".join(num(rem(mixed(skip(x)))) for x in (re.sub(r"%(\d[\d.,]*\d|\d)", r"\1%", src) if rel[:3] == "tr/" else src).split("\n") if "(wrong)" not in x and "<!--wrong-->" not in x)):
            errs.append("%s: wrong sum: %s" % (rel, b))
        for x in re.findall(r"\*\*|\{|\}", re.sub(r"\{[^{}]*,[^{}]*\}", "", re.sub(r"<[^>]+>", "", re.sub(r"<span class='code[^']*'>(?:<span[^>]*>[^<]*</span>|[^<]|<br>)*</span>", "", h)))):   # {1, 2} = a set
            errs.append("%s: leftover %s" % (rel, x))
        sh = shingle(w) if rel[:3] != "th/" else {hash("".join(w[i:i + 28])) for i in range(len(w) - 27)}
        if not src.startswith("!replace"):
            old = json.load(open(j, encoding="utf-8")).get("body_html", ""); old = shingle(words(old)) if rel[:3] != "th/" else (lambda t: {hash(t[i:i + 28]) for i in range(len(t) - 27)})(guide_th.MARK.sub("", "".join(re.findall(r"[^\W_]|[ก-๛]", re.sub(r"<svg.*?</svg>|<[^>]+>", " ", old, flags=re.S)))))
            if len(sh & old) > 0.03 * len(sh):
                errs.append("%s: repeats the lesson above it" % rel)
        for x in sh:
            seen.setdefault(x, []).append(rel)
        sizes = seen.setdefault("n", {}); sizes[rel] = len(sh)
    sizes = seen.pop("n", {})
    pair = {}
    for x, v in seen.items():
        for a in range(len(v)):
            for b in range(a):
                pair[(v[b], v[a])] = pair.get((v[b], v[a]), 0) + 1
    for (a, b), n in pair.items():
        if n > 0.1 * min(sizes[a], sizes[b]):
            errs.append("%s and %s: %d%% the same text" % (a, b, 100 * n / min(sizes[a], sizes[b])))
    return len(fs), errs


if __name__ == "__main__":
    c = sys.argv[1] if len(sys.argv) > 1 else "check"
    if c == "html":
        print(render(open(sys.argv[2], encoding="utf-8").read()))
    elif c == "next":
        us = [json.load(open(p, encoding="utf-8")) | {"_p": p} for p in glob.glob(os.path.join(CONTENT, sys.argv[2], "**", "*.json"), recursive=True)]
        cat = json.load(open(os.path.join(CONTENT, "catalog.json"), encoding="utf-8"))
        gs = {(g["country"], g["subject"], g["slug"]): g["sort"] for g in cat["grades"]}
        us.sort(key=lambda u: (u["country"], u["subject"], gs.get((u["country"], u["subject"], u["grade"]), 0), u["sort"]))
        todo = [u for u in us if not os.path.exists(path_of(u["_p"]))]
        print("%d of %d units have a guide" % (len(us) - len(todo), len(us)))
        for u in todo[:int(sys.argv[3]) if len(sys.argv) > 3 else 10]:
            print(os.path.relpath(u["_p"], CONTENT)[:-5])
    else:
        n, e = check()
        print("\n".join("ERROR " + x for x in e)); print("%d guide(s), %d error(s)" % (n, len(e))); sys.exit(1 if e else 0)
