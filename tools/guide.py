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
  ## Heading / ### Small heading         {3/4} = fraction         **bold**
  - item          1. step                | a | b |  (first row = header)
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
  !poly 0,0;4,0;4,2;0,2=A | c              !strip 8:8 8:8 -5:5 / ?:19 | c (bar model; - = taken away, / = next bar)
"""
import glob, html, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
CONTENT = os.path.join(ROOT, "content")
EXT = ".guide.md"
MIN_WORDS = 450
G, O, INK = "#006633", "#d98a1f", "#2b2b2b"


def inline(s):
    s = html.escape(s, quote=False).replace("'", "’")
    s = re.sub(r"\{(\w+)/(\w+)\}", r"<span class='fr'><span class='fn'>\1</span><span class='fd'>\2</span></span>", s)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)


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
    lo, hi, st = map(int, a[:3]); pts = [int(x) for x in a[3:]]
    n = (hi - lo) // st; W = 560; x = lambda v: 40 + (W - 80) * (v - lo) / (hi - lo)
    s = "<path d='M20 52H%d' stroke='%s' stroke-width='2.5'/>" % (W - 20, INK)
    for i in range(n + 1):
        v = lo + i * st; big = i in (0, n) or 2 * i == n
        s += "<path d='M%.1f %dV%d' stroke='%s' stroke-width='2'/>" % (x(v), 40 if big else 46, 64 if big else 58, INK)
        if big:
            s += "<text x='%.1f' y='84' text-anchor='middle' font-size='16' fill='%s'>%d</text>" % (x(v), INK, v)
    for p in pts:
        s += "<circle cx='%.1f' cy='52' r='7' fill='%s'/><text x='%.1f' y='30' text-anchor='middle' font-size='17' font-weight='700' fill='%s'>%d</text>" % (x(p), G, x(p), G, p)
    return fig(s, W, 94, "number line from %d to %d with %s marked" % (lo, hi, ", ".join(map(str, pts))), cap)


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


def mixed(v):
    w, q = divmod(round(v * 4), 4)
    f = {0: "", 1: "1/4", 2: "1/2", 3: "3/4"}[q]
    return (str(w) if w or not q else "") + (" " if w and q else "") + f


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
        s += "<path d='M%.1f %dv8' stroke='%s' stroke-width='2'/><text x='%.1f' y='%d' text-anchor='middle' font-size='16' fill='%s'>%s</text>" % (x, H, INK, x, H + 26, INK, mixed(v))
        s += "".join("<text x='%.1f' y='%d' text-anchor='middle' font-size='19' font-weight='700' fill='%s'>X</text>" % (x, H - 5 - 22 * j, G) for j in range(c))
    return fig(s, W * len(P) + 20, H + 34, "line plot: " + ", ".join("%d at %s" % (c, mixed(v)) for v, c in P), cap)


def graph(a, cap):
    """bar graph: step top name:value ..."""
    st, top = int(a[0]), int(a[1]); B = [x.rsplit(":", 1) for x in a[2:]]; W = 50 + 90 * len(B); H = 26 * (top // st); y = lambda v: 12 + H - H * v / top
    s = ""
    for v in range(0, top + 1, st):
        s += "<path d='M44 %.1fH%d' stroke='%s' stroke-width='%s'/><text x='36' y='%.1f' text-anchor='end' font-size='14' fill='%s'>%d</text>" % (y(v), W, INK if v == 0 else "#cfc8bb", 2 if v == 0 else 1, y(v) + 5, INK, v)
    for i, (n, v) in enumerate(B):
        v = int(v); x = 66 + 90 * i
        s += "<rect x='%d' y='%.1f' width='50' height='%.1f' fill='%s'/><text x='%d' y='%d' text-anchor='middle' font-size='15' fill='%s'>%s</text>" % (x, y(v), H * v / top, "#5aa57d", x + 25, H + 32, INK, n.replace("_", " "))
    return fig(s, W + 6, H + 42, "bar graph: " + ", ".join("%s %s" % (n.replace("_", " "), v) for n, v in B), cap)


def poly(a, cap):
    """shapes side by side; corners x,y joined by ; and the name after =  (0,0;4,0;4,2;0,2=A)"""
    U, X, s, H = 24, 14, "", 0; names = []
    for t in a:
        pts, _, n = t.partition("="); P = [tuple(map(float, p.split(","))) for p in pts.split(";")]; names.append(n)
        H = max(H, max(p[1] for p in P))
    for t in a:
        pts, _, n = t.partition("="); P = [tuple(map(float, p.split(","))) for p in pts.split(";")]; w = max(p[0] for p in P)
        s += "<path d='M%sZ' fill='#dcefe3' stroke='%s' stroke-width='2.5' stroke-linejoin='round'/>" % ("L".join("%.1f %.1f" % (X + U * x, 8 + U * y) for x, y in P), INK)
        s += "<text x='%.1f' y='%.1f' text-anchor='middle' font-size='16' font-weight='700' fill='%s'>%s</text>" % (X + U * w / 2, U * H + 32, G, n.replace("_", " "))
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


FIG = {"array": array, "line": line, "bars": bars, "clock": clock, "jumps": jumps, "grid": grid, "ruler": ruler,
       "plot": plot, "graph": graph, "poly": poly, "strip": strip}


def render(src):
    out, L, i = [], src.replace("\r", "").split("\n"), 0
    if L and L[0].strip() == "!replace":
        i = 1
    while i < len(L):
        t = L[i].strip()
        if not t:
            i += 1; continue
        m = re.match(r"(#{2,3}) (.+)", t)
        if m:
            n = len(m.group(1)); out.append("<h%d>%s</h%d>" % (n, inline(m.group(2)), n)); i += 1; continue
        if t.startswith(":::"):
            x = ["<div class='sn-ex'><span class='sn-ex-t'>%s</span>" % inline(t[3:].strip())]; i += 1
            while L[i].strip() != ":::":
                u = L[i].strip(); i += 1
                if u:
                    k = {"?": "q", "=": "a"}.get(u[0] if u[1:2] == " " else "", "s")
                    x.append("<p class='sn-ex-%s'>%s</p>" % (k, inline(u[2:] if k != "s" else u)))
            out.append("".join(x) + "</div>"); i += 1; continue
        if t.startswith("!"):
            a, _, cap = t[1:].partition("|"); a = a.split()
            out.append(FIG[a[0]](a[1:], cap.strip())); i += 1; continue
        if t.startswith("|"):
            rows = []
            while i < len(L) and L[i].strip().startswith("|"):
                rows.append([inline(c.strip()) for c in L[i].strip().strip("|").split("|")]); i += 1
            if len({len(r) for r in rows}) != 1:
                raise ValueError("table rows of different length: %s" % rows[0])
            out.append("<div class='sn-tw'><table class='sn-table'><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>" % (
                "".join("<th>%s</th>" % c for c in rows[0]),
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
            while i < len(L) and L[i].strip() and not re.match(r"[#!|]|:::|- |\d+\. ", L[i].strip()):
                p.append(L[i].strip()); i += 1
            out.append("<p>%s</p>" % inline(" ".join(p)))
    # small table of contents: links to the ## headings
    heads = [x for x in out if x.startswith("<h2>")]
    toc, k = [], 0
    for j, x in enumerate(out):
        if x.startswith("<h2>"):
            k += 1; out[j] = "<h2 id='g%d'>" % k + x[4:]; toc.append("<li><a href='#g%d'>%s</a></li>" % (k, x[4:-5]))
    return ("<nav class='sn-toc'><ol>%s</ol></nav>" % "".join(toc) if len(heads) > 2 else "") + "".join(out)


def path_of(unit_json):
    return unit_json[:-5] + EXT


def apply(u, unit_json):
    """the unit as it goes to the DB: lesson + guide"""
    p = path_of(unit_json)
    if os.path.exists(p):
        src = open(p, encoding="utf-8").read()
        u["body_html"] = render(src) if src.startswith("!replace") else u.get("body_html", "") + render(src)
    return u


# ---------------------------------------------------------------- checks
def words(s):
    return re.findall(r"\w+", re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", s, flags=re.S)).lower())


def shingle(w, n=8):
    return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}


def sums(src):
    """wrong whole-number sums such as 6 × 7 = 43"""
    num = r"\d[\d,]*"
    t = re.sub(r"\{[^}]*\}", "F", src).replace("**", "")
    bad = []
    for m in re.finditer(r"(?<![\w.,/×÷+−=] )(?<![\w.,/$])((?:\(?%s\)? [×÷+−] )+\(?%s\)?) = (%s)(?![\d/]|\.\d| [×÷+−F])" % (num, num, num), t):
        e = m.group(1).replace(",", "").replace("×", "*").replace("÷", "/").replace("−", "-")
        try:
            v = eval(re.sub(r"\b0+(\d)", r"\1", e), {"__builtins__": {}})
        except Exception:
            continue
        if abs(v - int(m.group(2).replace(",", ""))) > 1e-9:
            bad.append(m.group(0))
    return bad


def check():
    errs, seen = [], {}
    fs = sorted(glob.glob(os.path.join(CONTENT, "**", "*" + EXT), recursive=True))
    for f in fs:
        rel = os.path.relpath(f, CONTENT); j = f[:-len(EXT)] + ".json"
        if not os.path.exists(j):
            errs.append("%s: no unit with this name" % rel); continue
        src = open(f, encoding="utf-8").read()
        try:
            h = render(src)
        except Exception as e:
            errs.append("%s: %s" % (rel, e)); continue
        w = words(h)
        if len(w) < MIN_WORDS and len(re.sub(r"\s", "", " ".join(w))) < 1200:
            errs.append("%s: only %d words" % (rel, len(w)))
        # "(wrong)" on the line marks a mistake that is shown on purpose
        for b in sums("\n".join(x for x in src.split("\n") if "(wrong)" not in x)):
            errs.append("%s: wrong sum: %s" % (rel, b))
        for x in re.findall(r"\*\*|\{|\}", re.sub(r"<[^>]+>", "", h)):
            errs.append("%s: leftover %s" % (rel, x))
        sh = shingle(w)
        if not src.startswith("!replace"):
            old = shingle(words(json.load(open(j, encoding="utf-8")).get("body_html", "")))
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
