"""Maps, pictures and curves for the social studies sets (question types map, mapg, spot, cv). 360 x 240. Shapes: tools/map_data (public domain).
MAP[name] = (title, center lon, center lat, width in degrees or "usa"/"world", [parts], base): a part = (key, name, "words after: Tap the place. ..." , shape)
  shape: "Egypt,Sudan" countries | ("c", [(lon,lat)..], color) the land inside a rough outline (empires, regions; needs shapely) | "TX,NM" states | ("a", [(lon,lat)..], color) area | ("o", lon, lat) dot | ("r", [(lon,lat)..]) river or route
Built only when a set uses it, so a map costs nothing on other pages."""
import math, re
import guide_map as G
from pics_sci import P, E, R, T, HIT, K
W, H = 360, 240
TI = ["#f3d9a0", "#bfe0c0", "#c4daf0", "#f1c3bb", "#d9cdee", "#e6e0a6", "#bfe3e2", "#edcfe0"]
SEA, LAND, EDGE = "#e3f0fa", "#ece7da", "#b3ac9b"
MAP, PIC, CV = {}, {}, {}
def proj(cx, cy, w):
    if w == "usa":
        r = math.radians; f1, f2, f0, l0 = r(29.5), r(45.5), r(38), r(-96); n = (math.sin(f1) + math.sin(f2)) / 2; C = math.cos(f1) ** 2 + 2 * n * math.sin(f1); R0 = math.sqrt(C - 2 * n * math.sin(f0)) / n
        def alb(x, y): q = math.sqrt(C - 2 * n * math.sin(r(y))) / n; t = n * (r(x) - l0); return 184 + 462 * q * math.sin(t), 116 - 462 * (R0 - q * math.cos(t))
        return alb
    if w == "world": return lambda x, y: (x + 180, 118 - y * 1.12)
    f = math.cos(math.radians(cy)); s = W / (w * f); return lambda x, y: (W / 2 + (x - cx) * f * s, H / 2 - (y - cy) * s)
ak = lambda x, y: (44 + (((x if x < 0 else x - 360) + 152) * math.cos(math.radians(63))) * 1.55, 210 - (y - 63) * 1.75)
hi = lambda x, y: (106 + (x + 157.5) * 6, 224 - (y - 20.6) * 6.4)
_L = {}
def world(uk=0):
    """uk: the four nations and their neighbours in detail (map_data/uk.json, Natural Earth 1:10m)"""
    if not uk: return G.data("world")
    if "uk" not in _L: _L["uk"] = dict({k: r for k, r in G.data("world").items() if k != "United Kingdom"}, **{k: r + ([q for q in G.data("world")[k] if max(z[1] for z in q) < 44 or min(z[0] for z in q) > 5.5] if k == "France" else []) for k, r in G.data("uk").items()})
    return _L["uk"]
def land(q, only=None, uk=0):
    """rings of the land inside the polygon q (of some countries or states only)"""
    from shapely.geometry import Polygon; from shapely.ops import unary_union
    key = (only or "*") + "/uk" * uk
    if key not in _L:
        C, U = world(uk), G.data("us"); L = []
        for k in (only.split(",") if only else C):
            for r in U[k] if k in U and len(k) == 2 else C[{"USA": "United States of America"}.get(k, k)]:
                if len(r) < 4: continue
                R2 = [r]
                if k == "Antarctica" and max(z[0] for z in r) - min(z[0] for z in r) > 300: q0 = sorted(r); R2 = [q0 + [(180, -89.9), (-180, -89.9)]]
                elif any(abs(a[0] - b[0]) > 180 for a, b in zip(r, r[1:])): r = [(x + 360 if x < 0 else x, y) for x, y in r]; R2 = [r, [(x - 360, y) for x, y in r]]
                for r in R2: x = Polygon(r); L.append(x if x.is_valid else x.buffer(0))
        _L[key] = unary_union(L).buffer(.02).buffer(-.02)
    g = _L[key].intersection(Polygon(q).buffer(0)); return [[tuple(z) for z in x.exterior.coords] for x in getattr(g, "geoms", [g]) if x.geom_type == "Polygon" and x.area > .02]
def rings(k, pr, w, e, uk=0):
    C, U = world(uk), G.data("us")
    if len(k) == 2 and k in U:
        p = ak if w == "usa" and k == "AK" else hi if w == "usa" and k == "HI" else pr
        return G.rings([q for q in U[k] if k != "HI" or q[0][0] > -161], p, W, H, e)
    return G.rings(C[{"USA": "United States of America"}.get(k, k)], pr, W, H, e)
def blob(q):
    """a soft closed shape"""
    m = [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(q, q[1:] + q[:1])]
    return "M%.1f %.1f" % m[-1] + "".join("Q%.1f %.1f %.1f %.1f" % (a + b) for a, b in zip(q, m)) + "Z"
def cen(d):
    """middle of the biggest piece of a path"""
    best = None
    for s in d.split("M")[1:]:
        q = [tuple(map(float, z.split(" "))) for z in s.rstrip("Z").split("L")]; q = [(min(W, max(0, x)), min(H, max(0, y))) for x, y in q]
        a = sum(q[i - 1][0] * q[i][1] - q[i][0] * q[i - 1][1] for i in range(len(q))) / 2
        if abs(a) < 1: x, y = sum(z[0] for z in q) / len(q), sum(z[1] for z in q) / len(q)
        else:
            x = sum((q[i - 1][0] + q[i][0]) * (q[i - 1][0] * q[i][1] - q[i][0] * q[i - 1][1]) for i in range(len(q))) / 6 / a
            y = sum((q[i - 1][1] + q[i][1]) * (q[i - 1][0] * q[i][1] - q[i][0] * q[i - 1][1]) for i in range(len(q))) / 6 / a
        if not best or abs(a) > best[0]: best = (abs(a), x, y)
    return best[1:] if best else (180, 120)
def build(name):
    t, cx, cy, w, parts, *b = MAP[name]; b = b[0] if b else {}; pr = proj(cx, cy, w); e = .45 if w == "usa" else 1 if w == "world" or w > 100 else .6
    uk = b.get("uk", 0); used, small = set(), set(); out = []; C, U = world(uk), G.data("us")
    for i, (k, nm, does, sh) in enumerate(parts):
        c = b.get("color", {}).get(k) or TI[i % len(TI)]
        if isinstance(sh, str):
            L = [x.strip() for x in sh.split(",")]
            for x in L: assert x in C or x in U or x == "USA", (name, x)
            used |= set(L); d = "".join(rings(x, pr, w, e, uk) for x in L); assert d, (name, k); one = b.get("inner", 1)
            s = "".join("<path d='%s' fill='%s' stroke='#7d7767' stroke-width='1' stroke-linejoin='round'/>" % (rings(x, pr, w, e, uk), c) for x in L) if one else "<path d='%s' fill='%s' stroke='%s' stroke-width='.8'/>" % (d, c, c)
            x, y = cen(d); z = [list(map(float, v.split(" "))) for v in re.findall(r"[ML]([-\d.]+ [-\d.]+)", d)]
            if min(max(v[0] for v in z) - min(v[0] for v in z), max(v[1] for v in z) - min(v[1] for v in z)) < 20: small.add(k); s = "<circle cx='%.1f' cy='%.1f' r='12' fill='transparent'/>" % (x, y) + s
        elif sh[0] == "c":
            c = sh[2] if len(sh) > 2 and sh[2] else c; d = G.rings(land(sh[1], sh[3] if len(sh) > 3 else None, uk), pr, W, H, e); assert d, (name, k)
            s = "<path d='%s' fill='%s' fill-opacity='.92' stroke='#7d7767' stroke-width='1' stroke-linejoin='round'/>" % (d, c); x, y = cen(d)
        elif sh[0] == "a":
            d = "".join(blob([pr(*z) for z in q]) for q in (sh[1] if isinstance(sh[1][0], list) else [sh[1]])); q = [pr(*z) for z in (sh[1][0] if isinstance(sh[1][0], list) else sh[1])]; c = sh[2] if len(sh) > 2 else c
            s = "<path d='%s' fill='%s' fill-opacity='.8' stroke='#6d6758' stroke-width='1.4' stroke-linejoin='round'/>" % (d, c); x, y = sum(z[0] for z in q) / len(q), sum(z[1] for z in q) / len(q)
        elif sh[0] == "r":
            q = [pr(*z) for z in sh[1]]; d = G.smooth(q); c = sh[2] if len(sh) > 2 else "#2f7fc1"
            s = "<path d='%s' fill='none' stroke='transparent' stroke-width='16'/><path d='%s' fill='none' stroke='%s' stroke-width='3' stroke-linecap='round'/>" % (d, d, c); x, y = q[len(q) // 2]; y -= 18
        else:
            x, y = pr(sh[1], sh[2]); assert 8 < x < W - 8 and 8 < y < H - 8, (name, k, x, y); s = "<circle cx='%.1f' cy='%.1f' r='13' fill='transparent'/><circle cx='%.1f' cy='%.1f' r='6' fill='%s' stroke='#fff' stroke-width='2'/>" % (x, y, x, y, "#c0392b"); y += 22 if y < 30 else -20
        assert -8 < x < W + 8 and -8 < y < H + 8, (name, k, x, y)
        out.append([k, nm, does, s, round(min(330, max(30, x))), round(min(226, max(15, y)))])
    back = "<rect width='360' height='240' fill='%s'/>" % SEA; hide = b.get("hide", ()); st = w == "usa" or b.get("states")
    if w != "usa":
        for k in sorted(C):
            if k in used or k in hide or (k == "United States of America" and (st or "USA" in used)): continue
            d = rings(k, pr, w, e, uk)
            if d: back += "<path d='%s' fill='%s' stroke='%s' stroke-width='.8'/>" % (d, LAND, EDGE if b.get("borders", 1) else LAND)
    if st:
        for k in sorted(U):
            if k not in used and k != "DC" and not (w == "usa" and b.get("lower48") and k in ("AK", "HI")): back += "<path d='%s' fill='%s' stroke='%s' stroke-width='.8'/>" % (rings(k, pr, w, e, uk), LAND, EDGE)
    for r in b.get("rivers", ()): back += "<path d='%s' fill='none' stroke='#6aa9d8' stroke-width='2' stroke-linecap='round'/>" % G.smooth([pr(*z) for z in r])
    for q in b.get("text", ()): X, Y = pr(q[0], q[1]); back += G.label(X, Y, q[2], 11, "#5f7f98" if len(q) < 4 else q[3])
    out.sort(key=lambda p: 2 if "r='6'" in p[3] else 1 if p[0] in small else 0)      # dots on top of areas
    return {"t": t, "b": back, "p": out, "map": 1}
def world_bg():
    pr = proj(0, 0, "world"); return "".join(G.rings(r, pr, W, H, .9) for k, r in sorted(G.data("world").items()) if k != "Antarctica")
exec(open(__file__.replace("pics_soc.py", "pics_soc_maps.py"), encoding="utf-8").read())
exec(open(__file__.replace("pics_soc.py", "pics_soc_draw.py"), encoding="utf-8").read())
exec(open(__file__.replace("pics_soc.py", "pics_uk.py"), encoding="utf-8").read())
exec(open(__file__.replace("pics_soc.py", "pics_uk_draw.py"), encoding="utf-8").read())
