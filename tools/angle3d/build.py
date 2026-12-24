#!/usr/bin/env python3
"""Angles in 3D: us.py, uk.py, de.py … -> site/worksheets/inc/angle3d/{country}.json
   python3 tools/angle3d/build.py    (stops on a missing word, a dead link to a unit, or a body too close to another country)
   New country: copy the module that is closest, choose the scenes of that curriculum (tabs), write body and faq new (do not translate), add the code to COUNTRIES."""
import json, os, re, sys, itertools
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, "..", ".."); sys.path.insert(0, H)
COUNTRIES = ["us", "uk", "de", "fr", "kr", "in"]
import en
JS = open(os.path.join(R, "site/worksheets/assets/angle3d.js"), encoding="utf-8").read()
IMG = os.path.join(R, "site/worksheets/assets/a3")
def html(c):
    o, sec = [], []
    for b in c["body"]:
        k = b[0]
        if k == "h2": o.append('<h2 id="%s">%s</h2>' % (b[1], b[2])); sec.append((b[1], b[2]))
        elif k == "p": o.append("<p>%s</p>" % b[1])
        elif k in ("ul", "ol"): o.append("<%s>%s</%s>" % (k, "".join("<li>%s</li>" % x for x in b[1]), k))
        elif k == "go": o.append('<p><button type="button" class="a3-go" data-a3="%s">%s</button></p>' % (b[1], b[2])); assert b[1] in c["_ids"], b[1]
        elif k == "table": o.append('<div class="a3-tw"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % ("".join("<th>%s</th>" % x for x in b[1]), "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % x for x in r) for r in b[2])))
        elif k == "pics":
            o.append('<div class="a3-pics">')
            for i, t, d in b[1]:
                assert i in c["_ids"], i
                o.append('<div class="a3-pic"><img src="{img}%s-%s.webp" width="480" height="315" loading="lazy" decoding="async" alt="%s"><h3>%s</h3><p>%s</p><button type="button" class="a3-go" data-a3="%s">%s</button></div>' % (c["code"], i, t, t, d, i, c["card"][0]))
            o.append("</div>")
        else: raise SystemExit("unknown block " + k)
    return "\n".join(o), sec
def keys_of(i):
    a = JS.index("\n%s:{" % i); b = re.compile(r"\n\w+:\{(?:jump:\d,)?s0").search(JS, a + 5); t = JS[a:b.start() if b else JS.index("function z3(")]
    return set(re.findall(r'\bm\("(\w+)"[,)]', t)), t
out, texts = {}, {}
for cc in COUNTRIES:
    c = __import__(cc).CC; base = c.get("BASE", en.S); c["_ids"] = [i for t in c["tabs"] for i in t[1]]; s = {}
    for i in c["_ids"]:
        d = dict(base.get(i, {})); d.update(c["S"].get(i, {})); miss = [k for k in keys_of(i)[0] if k not in d and not (i == "real" and k.startswith("ladder"))]
        if "n" not in d or miss: raise SystemExit("%s: scene %s has no text for %s" % (cc, i, miss or "n"))
        s[i] = d
    for i in c["S"]: assert i in c["_ids"], (cc, i, "is not in tabs")
    for u in list(c["units"]) + [x[1] for x in c["links"]]:
        if not os.path.isfile(os.path.join(R, "content", cc, c["subject"], u + ".json")): raise SystemExit("%s: no unit %s" % (cc, u))
    for v in list(c["units"].values()) + list(c["grades"].values()): assert v in c["_ids"], (cc, v)
    b, sec = html(c)
    js = dict(opt=c["opt"], ui=c.get("UI", en.UI), tabs=[dict(l=l, s=x) for l, x in c["tabs"]], first=c["first"], s=s)
    out[cc] = dict({k: c[k] for k in ("subject", "slug", "title", "h1", "lead", "desc", "keys", "grades", "units", "card", "card_index", "toc", "faq", "faq_h", "links", "links_h", "teaches", "level")}, body=b, sec=sec, js=js)
    w = re.sub(r"<[^>]+>", " ", b + " " + " ".join(q + " " + a for q, a in c["faq"])).lower().split(); texts[cc] = (set(zip(w, w[1:], w[2:])), len(w))
for a, b in itertools.combinations(COUNTRIES, 2):
    n = len(texts[a][0] & texts[b][0]) / min(len(texts[a][0]), len(texts[b][0])); print("%s / %s: %.1f%% of 3-word runs in common" % (a, b, n * 100))
    if n > .15: raise SystemExit("too close: write the text of one country again")
D = os.path.join(R, "site/worksheets/inc/angle3d"); os.makedirs(D, exist_ok=True)
for cc, d in out.items():
    json.dump(d, open(os.path.join(D, cc + ".json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":")); print(cc, len(d["js"]["s"]), "scenes,", texts[cc][1], "words")
