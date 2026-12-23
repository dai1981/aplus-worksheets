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


FIG = {"array": array, "line": line, "bars": bars}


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
