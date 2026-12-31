# -*- coding: utf-8 -*-
"""
Pictures from Irish classrooms for the guides (used by guide.py):
  !euro 1c 5c 50c €1 €2 €10 | c           coins with their real relative sizes; €5 €10 €20 €50 €100 are notes
  !branch 8 + 5 > 2 3 / 13 - 5 > 3 2 | c  branching bonds: the last number of a sum is split into parts; / = next one
  !board 4,3 2,12 | c                     notation board, one row of counters for each number: t,u  h,t,u or th,h,t,u (more than 9 in a column is fine)
  !sum 367 + 258 / 563 - 128 / 47 x 6 | c written methods in the Irish layout: h t u on top, renamed digits small above the column
  !iecal March_2027 17=St_Patrick 1 | c   a calendar page (Monday first), marked days, with a name if there is one"""
import calendar
import math
from guide_ca import T
INK, G, O, R, GR = "#2b2b2b", "#006633", "#d98a1f", "#c93c37", "#8a938f"
COIN = {"1c": (16.25, "#d79a6c"), "2c": (18.75, "#d79a6c"), "5c": (21.25, "#d79a6c"), "10c": (19.75, "#ead08a"), "20c": (22.25, "#ead08a"), "50c": (24.25, "#ead08a"), "€1": (23.25, "#ead08a"), "€2": (25.75, "#e3e7ea")}
NOTE = {"€5": "#d3d8da", "€10": "#f1b9b0", "€20": "#b7d0ee", "€50": "#f4c993", "€100": "#bfe0b8"}


def euro(a, cap, fig):
    s, x, W, y = "", 8, 0, 34
    for t in a:
        r = 0 if t in NOTE else COIN[t][0] * 1.1
        w = 96 if t in NOTE else 2 * r
        if x > 8 and x + w > 520: W = max(W, x); x = 8; y += 66
        if t in NOTE: s += "<rect x='%.1f' y='%d' width='96' height='48' rx='4' fill='%s' stroke='%s' stroke-width='2'/>" % (x, y - 24, NOTE[t], INK) + T(x + 48, y + 7, t, 20)
        else:
            s += "<circle cx='%.1f' cy='%d' r='%.1f' fill='%s' stroke='%s' stroke-width='2'/>" % (x + r, y, r, COIN[t][1], INK)
            if t[0] == "€": s += "<circle cx='%.1f' cy='%d' r='%.1f' fill='%s' stroke='%s' stroke-width='1'/>" % (x + r, y, r * .7, "#e3e7ea" if t == "€1" else "#ead08a", INK)
            if t == "20c": s += "".join("<circle cx='%.1f' cy='%.1f' r='2.4' fill='#fff' stroke='%s' stroke-width='1.6'/>" % (x + r + r * math.sin(2 * math.pi * i / 7), y - r * math.cos(2 * math.pi * i / 7), INK) for i in range(7))
            s += T(x + r, y + 5, t, 15 if r > 19 else 13)
        x += w + 10
    return fig(s, int(max(W, x)), y + 34, "Euro money: " + ", ".join(a), cap)


def branch(a, cap, fig):
    s, x, names = "", 10, []
    for g in " ".join(a).split(" / "):
        L, P = g.split(" > "); L = L.replace("-", "−").replace("x", "×").split(); P = P.split(); X = []
        for t in L:
            w = 13 * len(t) + 8; X.append(x + w / 2); s += T(x + w / 2, 34, t, 25, INK); x += w + 8
        cx = X[-1]; d = 46
        xs = [cx + (i - (len(P) - 1) / 2) * d for i in range(len(P))]
        for px, t in zip(xs, P):
            s += "<path d='M%.1f 44L%.1f 74' stroke='%s' stroke-width='2.5'/><circle cx='%.1f' cy='90' r='17' fill='%s' stroke='%s' stroke-width='2'/>" % (cx, px, G, px, "#fdeccb" if px == xs[0] else "#dceee3", INK) + T(px, 97, t, 19)
        x = max(x, xs[-1] + 20) + 44; names.append("%s, where %s is %s" % (" ".join(L), L[-1], " and ".join(P)))
    return fig(s, int(x - 34), 112, "Branching bonds: " + "; ".join(names), cap)


HEAD = {2: "tu", 3: "htu", 4: ["th", "h", "t", "u"]}
COLR = {"u": "#f1c453", "t": "#6aa7e0", "h": "#e07a5f", "th": "#8fbf6b"}


def board(a, cap, fig):
    rows = [[int(v) for v in r.split(",")] for r in a]; n = len(rows[0]); H = HEAD[n]; cw, s, y = 112, "", 34
    for i, h in enumerate(H): s += "<rect x='%d' y='4' width='%d' height='28' fill='#e7f1ec' stroke='%s' stroke-width='1.5'/>" % (4 + i * cw, cw, INK) + T(4 + i * cw + cw / 2, 25, h, 18, G)
    y = 32
    for r in rows:
        k = max(1, max((v + 4) // 5 for v in r)); h = 18 * k + 14
        for i, v in enumerate(r):
            s += "<rect x='%d' y='%d' width='%d' height='%d' fill='#fff' stroke='%s' stroke-width='1.5'/>" % (4 + i * cw, y, cw, h, INK)
            for j in range(v): s += "<circle cx='%d' cy='%d' r='7' fill='%s' stroke='%s' stroke-width='1.4'/>" % (4 + i * cw + 20 + (j % 5) * 18, y + 16 + 18 * (j // 5), COLR[H[i]], INK)
        y += h
    return fig(s, n * cw + 8, y + 4, "Notation board with counters: " + "; ".join(", ".join("%d %s" % (v, H[i]) for i, v in enumerate(r)) for r in rows), cap)


def _sum(p, o, q):
    A, B = int(p), int(q); D = {"+": A + B, "-": A - B, "x": A * B}[o]; n = max(len(str(D)), len(p), len(q)); w = 32; x0 = 40
    X = lambda i: x0 + (n - 1 - i) * w + 16
    s = "".join(T(X(i), 16, h, 14, G) for i, h in enumerate(["u", "t", "h", "th", "tth"][:n]))
    top, small = {}, {}
    if o == "+":
        c = 0
        for i in range(n):
            v = A // 10 ** i % 10 + B // 10 ** i % 10 + c; c = v // 10
            if c: small[i + 1] = c
    elif o == "x":
        c = 0
        for i in range(len(p)):
            v = A // 10 ** i % 10 * B + c; c = v // 10
            if c and i + 1 < len(p): small[i + 1] = c
    else:
        d = [int(z) for z in p[::-1]]; e = [B // 10 ** i % 10 for i in range(len(d))]
        for i in range(len(d)):
            if d[i] < e[i]:
                j = i + 1
                while d[j] == 0: d[j] = 9; top[j] = 9; j += 1
                d[j] -= 1; top[j] = d[j]; d[i] += 10; top[i] = d[i]
    for i, v in (top or small).items(): s += T(X(i), 38, v, 15, R)
    for i, z in enumerate(p[::-1]):
        s += T(X(i), 66, z, 24, INK, False)
        if i in top: s += "<path d='M%.1f 68L%.1f 48' stroke='%s' stroke-width='2'/>" % (X(i) - 9, X(i) + 9, R)
    for i, z in enumerate(q[::-1]): s += T(X(i), 96, z, 24, INK, False)
    s += T(18, 96, {"+": "+", "-": "−", "x": "×"}[o], 24, INK, False) + "<path d='M6 106H%d' stroke='%s' stroke-width='2.2'/>" % (x0 + n * w, INK)
    for i, z in enumerate(str(D)[::-1]): s += T(X(i), 132, z, 24, G)
    return s, x0 + n * w


def ssum(a, cap, fig):
    s, x, M = "", 6, [m.split() for m in " ".join(a).replace("−", "-").replace("×", "x").split("/")]
    for p, o, q in M:
        g, w = _sum(p, o, q); s += "<g transform='translate(%d 0)'>%s</g>" % (x, g); x += w + 38
    return fig(s, x - 30, 142, "Written method: " + ", ".join(" ".join(m).replace("-", "−").replace("x", "×") for m in M), cap)


def iecal(a, cap, fig):
    name, year = a[0].split("_"); m = list(calendar.month_name).index(name); marks = {}
    for z in a[1:]:
        k, _, v = z.partition("="); marks[int(k)] = v.replace("_", " ")
    cw, ch = 62, 40; W = calendar.Calendar(0).monthdayscalendar(int(year), m)
    s = T(4 + 3.5 * cw, 20, "%s %s" % (name, year), 18, G)
    for i, d in enumerate("Mon Tue Wed Thu Fri Sat Sun".split()): s += T(4 + i * cw + cw / 2, 42, d, 14, O if i > 4 else INK)
    for r, w in enumerate(W):
        for i, d in enumerate(w):
            x, y = 4 + i * cw, 50 + r * ch
            s += "<rect x='%d' y='%d' width='%d' height='%d' fill='%s' stroke='%s' stroke-width='1'/>" % (x, y, cw, ch, "#fdeccb" if d in marks else "#fff", GR)
            if d: s += T(x + cw / 2, y + (17 if marks.get(d) else 26), d, 16) + (T(x + cw / 2, y + 33, marks[d], 11, INK, False) if marks.get(d) else "")
    return fig(s, 7 * cw + 8, 54 + len(W) * ch, "Calendar for %s %s, weeks start on Monday" % (name, year), cap)


def _sets():
    import os, sys
    h = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig")
    for x in (h, os.path.join(h, "sets")):
        if x not in sys.path: sys.path.append(x)
    import pics_sci, pics_sci_ie, pics_mth_sg, pics_sci_sg, pics_sci_ca, pics_mth_in, pics_mth_za, pics_mth_fr, pics_mth_br, pics_mth_es, pics_mth_it, pics_mth_mx, pics_mth_ar, guide_za
    pics_sci.PIC.update(pics_sci_ca.PIC); pics_sci.PIC.update(pics_mth_sg.PIC); pics_sci.PIC.update(pics_sci_sg.PIC)
    for k, v in list(pics_mth_ar.PIC.items()) + list(pics_mth_mx.PIC.items()) + list(pics_mth_it.PIC.items()) + list(pics_mth_br.PIC.items()) + list(pics_mth_es.PIC.items()) + list(pics_mth_fr.PIC.items()) + list(pics_mth_in.PIC.items()) + list(pics_mth_za.PIC.items()): pics_sci.PIC.setdefault(k, v)
    import pics_mth_th, pics_sci_th, pics_cs_th; pics_sci.PIC.update(pics_cs_th.PIC); pics_sci.PIC.update(pics_mth_th.PIC); pics_sci.PIC.update(pics_sci_th.PIC)
    import pics_mth_ch; pics_sci.PIC.update(pics_mth_ch.PIC); import pics_sci_de, pics_sci_de2, pics_cs_de; [pics_sci.PIC.setdefault(k, v) for m in (pics_sci_de, pics_sci_de2, pics_cs_de) for k, v in m.PIC.items()]
    import pics_mth_se; pics_sci.PIC.update(pics_mth_se.PIC); import pics_cs_tr; pics_sci.PIC.update(pics_cs_tr.PIC); import pics_cs_vn; pics_sci.PIC.update(pics_cs_vn.PIC); import pics_cs_id; pics_sci.PIC.update(pics_cs_id.PIC); import pics_mth_kr, pics_sci_kr; pics_sci.PIC.update(pics_mth_kr.PIC); pics_sci.PIC.update(pics_sci_kr.PIC); import pics_cs_ar, pics_sci_ar, pics_cs_mx, pics_sci_mx, pics_sci_fr, pics_sci_es, pics_sci_br, pics_cs_br, pics_sci_it; pics_sci.PIC.update(pics_sci_ar.PIC); pics_sci.PIC.update(pics_cs_ar.PIC); pics_sci.PIC.update(pics_sci_it.PIC); pics_sci.PIC.update(pics_cs_br.PIC); pics_sci.PIC.update(pics_sci_fr.PIC); pics_sci.PIC.update(pics_sci_es.PIC); pics_sci.PIC.update(pics_sci_br.PIC); pics_sci.PIC.update(pics_sci_mx.PIC); pics_sci.PIC.update(pics_cs_mx.PIC)
    import pics_sci_id, pics_mth_vn, pics_sci_vn; pics_sci.PIC.update(pics_sci_vn.PIC); pics_sci.PIC.update(pics_mth_vn.PIC); pics_sci.PIC.update(pics_sci_id.PIC)
    import pics_mth_nl; pics_sci.PIC.update(pics_mth_nl.PIC); import pics_sci_nl; pics_sci.PIC.update(pics_sci_nl.PIC); import pics_cs_nl; pics_sci.PIC.update(pics_cs_nl.PIC)
    import pics_sci_pl; pics_sci.PIC.update(pics_sci_pl.PIC); import pics_cs_pl; pics_sci.PIC.update(pics_cs_pl.PIC)
    import pics_sci_se; pics_sci.PIC.update(pics_sci_se.PIC); import pics_cs_se; pics_sci.PIC.update(pics_cs_se.PIC); import pics_cs_no; pics_sci.PIC.update(pics_cs_no.PIC)
    import pics_mth_tr, pics_sci_tr; pics_sci.PIC.update(pics_mth_tr.PIC); pics_sci.PIC.update(pics_sci_tr.PIC)
    for k in guide_za.PIC: pics_sci.IC.setdefault("za-" + k, guide_za.pic(k, 0, 0, 1.4))
    return pics_sci, pics_sci_ie


def pic(a, cap, fig):
    """!pic ie-cow [only,these,ids] | caption : a labelled picture of the figure packs (tools/fig/sets/pics_sci*.py)"""
    A, B = _sets(); sw = a[0].startswith("chs-"); a = ["de-" + a[0][4:]] + list(a[1:]) if sw else a   # chs-… = the German picture in Swiss spelling
    t, base, parts = (B.PIC.get(a[0]) or A.PIC[a[0]])
    if sw: t = t.replace("ß", "ss"); parts = [(p[0], p[1].replace("ß", "ss"), p[2], p[3], min(max(p[4], len(p[1]) * 3.7 + 4), 356 - len(p[1]) * 3.7), p[5]) for p in parts]
    only = a[1].split(",") if len(a) > 1 else None; s = base + "".join(p[3] for p in parts)
    if a[0][:3] in ("fr_", "es_", "br_", "it_", "mx_", "ar_"):
        import pics_mth_fr, pics_mth_es, pics_mth_br, pics_mth_it, pics_mth_mx, pics_mth_ar; sh = {**pics_mth_ar.SHORT, **pics_mth_mx.SHORT, **pics_mth_it.SHORT, **pics_mth_fr.SHORT, **pics_mth_es.SHORT, **pics_mth_br.SHORT}.get(a[0], {}); parts = [(p[0], sh.get(p[0], p[1])) + tuple(p[2:]) for p in parts]
    if a[0][:3] == "ch_":
        import pics_mth_ch; sh = pics_mth_ch.SHORT; parts = [(p[0], sh.get(p[0], p[1])) + tuple(p[2:]) for p in parts]
    if a[0][:3] in ("ch_", "fr-", "es-", "br-", "it-", "mx-", "ar-", "id-", "id_", "vn_", "vn-", "tr_", "tr-", "trd", "nl_", "nl-", "nld", "pl-", "pld", "se-", "se_", "sed") or a[0][-3:] in ("_br", "_it"): parts = [tuple(p[:4]) + (min(max(p[4], len(p[1]) * 3.7 + 4), 356 - len(p[1]) * 3.7), p[5]) for p in parts]   # keep long French names inside
    for p in parts:
        if p[1] and (only is None or p[0] in only):
            s += "<text x='%s' y='%s' text-anchor='middle' font-size='13' font-weight='700' fill='#1d2b25' stroke='#fff' stroke-width='3.4' stroke-linejoin='round' style='paint-order:stroke' dominant-baseline='middle'>%s</text>" % (p[4], p[5], p[1].replace("'", "’").replace("esophagus", "oesophagus"))
    return fig(s, 360, 240, t + ": " + ", ".join(p[1] for p in parts if p[1]), cap)


def icon(k, x, y, s):   # the Irish animals and things, and the icons of the figures
    A, B = _sets(); d = B.IC.get(k) or getattr(A, "IC", {}).get(k)
    return d and "<g transform='translate(%.1f %.1f) scale(%.3f)'>%s</g>" % (x, y, s, d)


FIG = {"pic": pic, "euro": euro, "branch": branch, "board": board, "sum": ssum, "iecal": iecal}
