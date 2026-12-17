# -*- coding: utf-8 -*-
"""
US: AP exam practice, 1000 questions per unit (50 sets × 20, easy → exam level).
country `us`, subject `ap` (name "AP"), grade = the AP course:
  biology, chemistry, physics-1, environmental-science, calculus-ab, precalculus, statistics

  python3 tools/us_ap.py biology [slug|n …] [--dry]

Units follow the College Board Course and Exam Description (CED) units (tools/us_ap_units.py).
Sources are this site's generators for the same content (US high school, England A level, India
Class 11–12, Ontario Grade 12, Australia Year 11–12): they run in a sandbox with shifted random
seeds (as uk_gcse_exam.py), the variants are pooled (duplicates removed, names hidden), American
spelling is applied (ph_sci.us), and the items are spread over the 50 sets by level.
Own makers (us_ap_own.MAKERS) fill topics the sources do not cover.
seed: 2100000 + 1000 × course + sort.
"""
import glob, json, os, random, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
SB = "/tmp/claude-0/us_ap_sb"
VAR = os.path.join(SB, "var")
UPDATED = "2026-12-16"
sys.path.insert(0, HERE)
from ws_common import write_unit, balance
import uk_gcse_exam as G
import ph_sci

TIERS = ["Starter", "Core", "Stretch", "Challenge", "Exam level"]
NAMES = G.NAMES
LEAK = re.compile(r"\b(Year (?:[1-9]|1[0-3])\b|KS[1-5]\b|[Kk]ey [Ss]tage|A[ -]level|GCSE|SATs?\b|11\+|National Curriculum|"
                  r"programmes? of study|NCERT|CBSE|Class (?:9|1[0-2])\b|Grade (?:9|1[0-2])\b|Ontario|SBI[34]U|SCH[34]U|SPH[34]U|"
                  r"NGSS|Common Core|Senior Secondary|Australian?|Australia|India|Indian|rupees?|₹|£|pence|Unit [1-4]\b|"
                  r"pupils?|mol dm|dm³|dm⁻³|\bMr\b|\bAr\b|HSC|ATAR|VCE|WACE|QCE)")
GPFX = {("us", "science"): {"biology": "bio", "chemistry": "chem", "physics": "phys", "earth-and-space-science": "ess"},
        ("us", "math"): {"algebra-1": "a1", "geometry": "ge", "algebra-2": "a2", "precalculus": "pc"}}
CC = {"ca-on": "caon", "ca-bc": "cabc"}


def script(src):
    if "@" in src:
        path, sc = src.split("@")
        return sc.split() + [path.split("/")[-1]]
    cc, subj, grade, slug = src.split("/")
    m = GPFX.get((cc, subj), {})
    if grade in m:
        g = m[grade]
    else:
        n = re.search(r"(\d+)$", grade).group(1)
        g = {"year": "y", "class": "c", "grade": "g"}[grade.split("-")[0]] + n
    p = os.path.join(HERE, "gen_%s_%s_%s_%s.py" % (CC.get(cc, cc), subj, g, slug.replace("-", "_")))
    assert os.path.exists(p), p
    return [os.path.basename(p)]


def sandbox():
    if not os.path.isdir(os.path.join(SB, "tools")):
        os.makedirs(SB, exist_ok=True)
        subprocess.check_call(["cp", "-rs", HERE, os.path.join(SB, "tools")])
    for f in os.listdir(HERE):
        d = os.path.join(SB, "tools", f)
        if not os.path.lexists(d):
            os.symlink(os.path.join(HERE, f), d)
    os.makedirs(os.path.join(SB, "content"), exist_ok=True)
    shutil.copy(os.path.join(ROOT, "content", "catalog.json"), os.path.join(SB, "content"))
    open(os.path.join(SB, "run_shift.py"), "w").write(G.RUN_SHIFT)


def variant(src, k):
    path = src.split("@")[0]
    dst = os.path.join(VAR, path, "%d.json" % k)
    if os.path.exists(dst):
        return dst
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    out = os.path.join(SB, "content", path + ".json")
    sc = script(src)
    cmd = [os.path.join(SB, "tools", sc[0])] + sc[1:]
    r = None
    for t in range(3):
        before = os.path.getmtime(out) if os.path.exists(out) else 0
        try:
            r = subprocess.run(["python3", os.path.join(SB, "run_shift.py"), "ap%d" % (k + 1000 * t)] + cmd,
                               cwd=os.path.join(SB, "tools"), capture_output=True, text=True, timeout=900)
        except subprocess.TimeoutExpired:
            continue
        if r.returncode == 0 and os.path.exists(out) and os.path.getmtime(out) != before:
            shutil.copy(out, dst)
            return dst
    if k == 1:
        print("FAIL", src, ((r and r.stderr) or "")[-400:], flush=True)
    return None


CHEM_FIX = [(r"\bmol L⁻¹", "M"), (r"\bmol/L\b", "M"), (r"cm³", "mL"), (r"\bM<sub>r</sub>", "molar mass"),
            (r"\bA<sub>r</sub>", "atomic mass"), (r"\bp\.d\.", "potential difference"), (r"\bgradient\b", "slope"),
            (r"\bGradient\b", "Slope"), (r"\bcosec\b", "csc"), (r"\bfactorise", "factor"), (r"\bFactorise", "Factor"),
            (r"\bbrackets\b", "parentheses"), (r"\bbracket\b", "parenthesis"), (r"\bstudents?' t", "Student's t"),
            (r"\bOptimisation", "Optimization"), (r"\boptimisation", "optimization"), (r"\bsquare units\b", "square units")]
CHEM_FIX = [(re.compile(a), b) for a, b in CHEM_FIX]
UNIT2 = re.compile(r"\b([A-Za-zμΩ°]+) ([A-Za-z]+)⁻¹ ([A-Za-z]+)⁻¹")
UNIT1 = re.compile(r"\b([A-Za-zμΩ°]+) ([A-Za-z]+)⁻¹")
UNIT1b = re.compile(r"\b([A-Za-zμΩ°]+) ([A-Za-z]+)⁻²")


def fx(s):
    for rx, b in CHEM_FIX:
        s = rx.sub(b, s)
    s = UNIT2.sub(r"\1/(\2·\3)", s)
    s = UNIT1b.sub(r"\1/\2²", s)
    s = UNIT1.sub(r"\1/\2", s)
    s = s.replace("mol dm", "M").replace("dm³", "L")
    for a, b in (("mol⁻² L² s⁻¹", "M⁻² s⁻¹"), ("mol⁻¹ L s⁻¹", "M⁻¹ s⁻¹"), ("mol⁻¹ L", "M⁻¹"), ("mol⁻² L²", "M⁻²"), ("mol² L⁻²", "M²"),
                 ("spanners", "wrenches"), ("spanner", "wrench"), (" Nm", " N·m"), ("the moment about", "the torque about"), ("The moment about", "The torque about")):
        s = s.replace(a, b)
    s = ph_sci.us(s)
    s = re.sub(r"\b([12]),(\d{2}0)s\b", r"\1\2s", s)
    s = re.sub(r"(?<![\d.,])(\d{7,})(?![\d.,])", lambda m: "{:,}".format(int(m.group(1))), s)
    s = re.sub(r"\b([Aa]) (?=(?:8[\d.,]*|1[18](?:\.\d+)?)\b)", r"\1n ", s)
    return s


def us_item(it):
    f = fx
    it["q"] = f(it["q"])
    it["c"] = [f(c) for c in it["c"]]
    if it.get("e"):
        it["e"] = f(it["e"])
    return it


def plain(t):
    return G.plain(t)


def key(it):
    k = G.key(it)
    return re.sub(r"(\d)\.0+\b(?!\d)", r"\1", k)


def shape(it):
    q = re.sub(r"\s+", " ", NAMES.sub("N", re.sub(r"<[^>]+>", " ", it["q"]))).strip()
    return re.sub(r"[−-]?\d[\d,.]*", "#", q)


DROP = None
HIST = False
YRC = re.compile(r"(?<![\d,$])([129]),(\d{3})(?!\d)")
BCE = re.compile(r"(?<![\d,$])([1-9]),(\d{3})(?=\s*(?:–\s*[\d,]+\s*)?B?CE\b|–\d)")


def _yr(m):
    v = int(m.group(1) + m.group(2))
    return str(v) if v <= 2099 or m.group(0) == "9,066" else m.group(0)


DOT2 = re.compile(r"(D\.C|[ap]\.m|U\.S|Jr|St)\.\.(?!\.)")
NEG = re.compile(r"(^|[\s(\[,=;:{]|<sub>|<sup>)-(?=\d)")


def ok_item(it):
    us_item(it)
    for kk in ("q", "e"):
        if it.get(kk):
            it[kk] = NEG.sub(r"\1−", it[kk])
    it["c"] = [NEG.sub(r"\1−", c) for c in it["c"]]
    for kk in ("q", "e"):
        if it.get(kk):
            it[kk] = DOT2.sub(r"\1.", it[kk])
    it["c"] = [DOT2.sub(r"\1.", c) for c in it["c"]]
    if HIST:
        for kk in ("q", "e"):
            if it.get(kk):
                it[kk] = BCE.sub(r"\1\2", YRC.sub(_yr, it[kk])).replace("D.C..", "D.C.")
        it["c"] = [BCE.sub(r"\1\2", YRC.sub(_yr, c)) for c in it["c"]]
    if re.search(r"\byears?\b|\bwhen did\b|came first", plain(it["q"]), re.I):
        it["c"] = [re.sub(r"^(1\d),(\d{2})$", r"\1\2", re.sub(r"^1,(\d{3})$", r"1\1", c)) for c in it["c"]]
    if DROP and DROP.search(plain(it["q"])):
        return False
    G.sing(it)
    if len({plain(c).lower() for c in it["c"]}) != 4:
        return False
    t = plain(" ".join([it["q"], it.get("e", "")] + list(it["c"])))
    return not LEAK.search(t) and not ph_sci_bad(t)


_BRIT = re.compile(r"\b(colour|favourite|behaviour|neighbour|centre|metre|litre|organis(?:e|ed|ing|ation)|realis(?:e|ed)|grey|mum|maths|"
                   r"theatre|travelled|jewellery|aluminium|sulphur|haem\w*|oesophag\w*|analys(?:e|ed|ing)|fibre|programme|whilst|"
                   r"tonnes?|anticlockwise|torch|petrol)\b", re.I)


def ph_sci_bad(t):
    return bool(_BRIT.search(t))


def pool(srcs, need, step=8, kmax=64, own=None, cap=None, k0=0):
    sandbox()
    got = {s: [] for s in srcs}
    seen = set()
    shp = {}
    cap = cap or max(12, need // 40)
    k = 1
    while True:
        with ThreadPoolExecutor(max_workers=min(8, max(1, len(srcs)))) as ex:
            res = list(ex.map(lambda s: [p for p in (variant(s, j + k0) for j in range(k, k + step)) if p], srcs))
        for s, paths in zip(srcs, res):
            for p in paths:
                u = json.load(open(p))
                for si, st in enumerate(u["sets"]):
                    for it in st["items"]:
                        if not ok_item(it):
                            continue
                        kk = key(it)
                        if kk in seen:
                            continue
                        seen.add(kk)
                        sh = shape(it)
                        if shp.get(sh, 0) >= cap:
                            continue
                        shp[sh] = shp.get(sh, 0) + 1
                        got[s].append((si * 5 // len(u["sets"]), it))
        k += step
        if own and "own" not in got:
            got["own"] = own_items(own, seen, shp, cap)
        tot = sum(len(v) for v in got.values())
        print("  pool k=%d: %d" % (k - 1, tot), {s.split("/")[-1][:24]: len(v) for s, v in got.items()}, flush=True)
        if tot >= need or k - 1 >= kmax:
            return {s: v for s, v in got.items() if v}, tot


OWN_MODS = ["us_ap_own", "us_ap_own2", "us_ap_econ", "us_ap_psych", "us_ap_gov", "us_ap_hug", "us_ap_ush", "us_ap_wh", "us_ap_physc", "us_ap_lang", "us_ap_lit", "us_ap_cogo", "us_ap_euro", "us_ap_music", "us_ap_arth", "us_ap_aas"]


def own_items(spec, seen, shp, cap, tries=60000):
    """spec: [(n, maker_name), …] from us_ap_own.MAKERS"""
    import us_ap_own, us_adult_own
    out = []
    for n, name0 in spec:
        name = name0.split("@")[0]
        mk = next((m.MAKERS[name] for m in map(__import__, OWN_MODS) if name in m.MAKERS), None) or us_adult_own.MAKERS[name]
        R = random.Random("ap-own:" + name0)
        got = 0
        for t in range(tries):
            if got >= n:
                break
            lv = R.random()
            it = mk(R, lv)
            if not it or not ok_item(it):
                continue
            kk = key(it)
            if kk in seen:
                continue
            sh = shape(it)
            if shp.get(sh, 0) >= cap:
                continue
            shp[sh] = shp.get(sh, 0) + 1
            seen.add(kk)
            out.append((min(4, int(lv * 5)), it))
            got += 1
        if got < n:
            print("  own %s: only %d of %d" % (name0, got, n), flush=True)
    return out


FAQ_BAD = re.compile(r"worksheet|Year \d|KS\d|[Kk]ey [Ss]tage|National Curriculum|programmes? of study|NCERT|CBSE|Class \d|"
                     r"Grade \d|Ontario|Australia|India|A level|GCSE|NGSS|syllabus|curriculum|textbook|chapter|\bSAT\b|\bACT\b|PSAT", re.I)


def texts(u):
    body, faq = u.get("body"), list(u.get("faq") or [])
    for s in u["src"]:
        p = variant(s, 1)
        if not p:
            continue
        x = json.load(open(p))
        if not body and not s.startswith(("in/", "uk/", "au/")):
            body = x["body_html"]
        for f in x["faq"]:
            if not FAQ_BAD.search(f["q"] + f["a"]) and f["q"] not in [g["q"] for g in faq]:
                faq.append({"q": fx(f["q"]), "a": fx(f["a"])})
    if not body:
        x = json.load(open(variant(u["src"][0], 1)))
        body = x["body_html"]
    return fx(body), faq[:5]


BAD = []


def make(sect, u, sort, dry):
    import us_ap_units as UN
    cname, url, std0 = UN.SECT[sect]
    R = random.Random(2100000 + 1000 * (UN.ORDER.index(sect) + 1) + sort)
    global DROP
    DROP = re.compile(u["drop"]) if u.get("drop") else None
    got, tot = pool(u["src"], 1150, own=u.get("own"), k0=u.get("k0", 0))
    sets, n = G.arrange(got, R)
    if not sets:
        BAD.append((u["slug"], "only %d sets (%d unique)" % (n, tot)))
        print("SHORT", u["slug"], n, tot, flush=True)
        return
    body, faq = texts(u)
    for a, b in UN.BODY_FIX:
        body = re.sub(a, b, body)
    title = "AP %s: %s" % (cname, u["title"])
    seo = "AP %s %s – 1000 Practice Questions with Answers" % (cname, u["title"])
    meta = ("Free AP %s practice: 1000 multiple-choice questions on %s with answers and explanations, from the basics to AP exam level."
            % (cname, u["short"].lower()))
    for t in (title, u["kb"], u["ks"], seo, meta):
        assert "<" not in t, t
    assert len(title) <= 80 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (title, u["kb"], u["ks"])
    unit = {"slug": u["slug"], "title": title, "seo_title": seo, "short_title": u["short"], "domain": u["dom"],
            "standard_code": "AP %s %s" % (cname, u["code"]), "standard_url": url,
            "standard_text": u["std"] + " (" + std0 + ")",
            "meta_desc": meta, "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
            "faq": faq, "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    lk = LEAK.findall(plain(body + " " + " ".join(f["q"] + " " + f["a"] for f in faq)))
    if lk:
        BAD.append((u["slug"], lk[:5]))
    balance(unit["sets"], random.Random("pos:ap" + u["slug"]))
    print(u["slug"], "unique pool", tot, flush=True)
    if dry:
        if os.environ.get("APDUMP"):
            json.dump(unit, open(os.path.join(os.environ["APDUMP"], u["slug"] + ".json"), "w"), ensure_ascii=False, indent=0)
        return
    write_unit("us", "ap", sect, unit)


if __name__ == "__main__":
    import us_ap_units as UN
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    sect, want = args[0], args[1:]
    HIST = sect in ("us-history", "world-history", "european-history", "art-history", "african-american-studies")
    if sect in ("human-geography", "us-history", "world-history", "european-history", "comparative-government-and-politics", "art-history", "african-american-studies"):
        LEAK = re.compile(LEAK.pattern.replace("Australian?|Australia|India|Indian|", ""))
    us = UN.units(sect)
    for i, u in enumerate(us, 1):
        if not want or u["slug"] in want or str(i) in want:
            make(sect, u, i, dry)
            print("ok", u["slug"], flush=True)
    for b in BAD:
        print("BAD", b)
