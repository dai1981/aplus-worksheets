# -*- coding: utf-8 -*-
"""
Singapore: PSLE and O-Level practice, 1000 questions per unit (50 sets × 20, easy → exam level).
country `sg`, subject `psle` (name "PSLE") or `o-level` (name "O-Level"), grade = the paper:
  psle:    mathematics, science, english-language
  o-level: mathematics, additional-mathematics, physics, chemistry, biology, english-language, computing

  python3 tools/sg_exam.py psle mathematics [slug|n …] [--dry]

Sources (tools/sg_exam_units.py) are this site's Singapore units:
  ("maths", "primary-6", slug)      tools/gen_sg_maths_p6_<slug>.py   (secondary-N: gen_sg_maths_sN_…)
  ("science", "primary-5", slug)    tools/gen_sg_science_p5_<slug>.py (secondary-N: gen_sg_science_sN_…)
  ("english", "primary-6", slug)    tools/sg_eng.py primary-6 <slug>
  ("computer-science", "secondary-3", slug)  tools/sg_cs.py secondary-3 <slug>
  ("maths", "jc-1", slug)           tools/sg_jc.py jc-1 <slug>
They run in a sandbox (/tmp/claude-0/sg_exam_sb) with shifted seeds (the engine of uk_gcse_exam.py),
the variants are pooled without duplicates and spread over 50 sets by level.
seed: 2600000 (psle) / 2700000 (o-level) + 1000 × paper + sort.
"""
import glob, json, os, random, re, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
import uk_gcse_exam as G
from ws_common import write_unit, balance

UPDATED = "2026-12-17"
G.SB = "/tmp/claude-0/sg_exam_sb"
G.VAR = os.path.join(G.SB, "var")


def _names():
    out = set()
    for p in glob.glob(os.path.join(HERE, "gen_sg_*.py")) + glob.glob(os.path.join(HERE, "sg_*.py")) + [os.path.join(HERE, "ws_common.py"), os.path.join(HERE, "uk_ks3.py")]:
        for m in re.finditer(r"^(?:GIRLS|BOYS)\s*=\s*\[([^\]]*)\]", open(p, encoding="utf-8").read(), re.M):
            out.update(re.findall(r'"([^"]+)"', m.group(1)))
    return out


G.NAMES = re.compile(r"\b(%s)\b" % "|".join(sorted(_names(), key=len, reverse=True)))
G.LEAK = re.compile(r"\b(Year (?:[1-9]|1[0-3])\b|KS[1-5]\b|[Kk]ey [Ss]tage|A[ -]level|SATs?\b|11\+|GCSE|National Curriculum|programmes? of study|NAPLAN|England)")
TIERS = {"psle": ["Foundation", "Core", "Stretch", "Challenge", "PSLE level"],
         "o-level": ["Foundation", "Core", "Stretch", "Challenge", "O-Level standard"]}


G.RUN_SHIFT = G.RUN_SHIFT.replace("random.Random.seed = seed\n",
    "random.Random.seed = seed\nrandom.seed = lambda a=None, version=2: seed(random._inst, a, version)\n")
_FILES = {}


def gen_file(subj, grade, slug):
    """the gen_sg_<subj>_<p|s>N_*.py that writes content/sg/<subj>/<grade>/<slug>.json"""
    lv = grade.split("-")
    pre = "gen_sg_%s_%s%s_" % (subj, lv[0][0], lv[1])
    if (subj, grade) not in _FILES:
        m = {}
        slugs = [os.path.basename(x)[:-5] for x in glob.glob(os.path.join(ROOT, "content", "sg", subj, grade, "*.json"))]
        for f in sorted(glob.glob(os.path.join(HERE, pre + "*.py"))):
            name = os.path.basename(f)[len(pre):-3].replace("_", "-")
            if name in slugs:
                m.setdefault(name, os.path.basename(f))
                continue
            t = open(f, encoding="utf-8").read()
            hit = [x for x in slugs if '"%s"' % x in t]
            if len(hit) == 1:
                m.setdefault(hit[0], os.path.basename(f))
        _FILES[(subj, grade)] = m
    m = dict(_FILES[(subj, grade)])
    m.setdefault("parallelograms-rhombuses-and-trapeziums", "gen_sg_maths_p5_quadrilaterals.py")
    return m[slug]


def _cmd(src):
    subj, grade, slug = src
    T = os.path.join(G.SB, "tools")
    lv = grade.split("-")
    if subj in ("maths", "science") and lv[0] in ("primary", "secondary"):
        cmd = [os.path.join(T, gen_file(subj, grade, slug))]
    elif subj == "ukal":
        return [os.path.join(T, "gen_uk_maths_y12_%s.py" % slug.replace("-", "_"))], os.path.join(G.SB, "content", "uk", "maths", "year-12", slug + ".json")
    elif subj.startswith("uk-"):
        s2 = subj[3:]
        y = grade.split("-")[1]
        if s2 == "science":
            cmd = [os.path.join(T, "gen_uk_science_y%s_%s.py" % (y, slug.replace("-", "_")))]
        elif s2 == "english":
            cmd = [os.path.join(T, "uk_eng.py"), grade, slug]
        else:
            cmd = [os.path.join(T, "uk_cs.py"), grade, slug]
        return cmd, os.path.join(G.SB, "content", "uk", s2, grade, slug + ".json")
    elif subj == "naplan":
        return [os.path.join(T, "au_naplan.py"), grade, slug], os.path.join(G.SB, "content", "au", "naplan", grade, slug + ".json")
    elif subj == "maths":
        cmd = [os.path.join(T, "sg_jc.py"), grade, slug]
    elif subj == "english":
        cmd = [os.path.join(T, "sg_eng.py"), grade, slug]
    else:
        cmd = [os.path.join(T, "sg_cs.py"), grade, slug]
    return cmd, os.path.join(G.SB, "content", "sg", subj, grade, slug + ".json")


G._cmd = _cmd
G._vdir = lambda src: os.path.join(G.VAR, *src[:3])

# --- other countries' units, made Singaporean -------------------------------------------------
AU_LEAK = re.compile(r"\b(Australia\w*|Aussie|Sydney|Melbourne|Brisbane|Perth|Adelaide|Hobart|Darwin|Canberra|Queensland|Victoria|Tasmania|NSW|"
                     r"Murray|Kosciuszko|Uluru|GST|AFL|footy|NAPLAN|kangaroos?|koalas?|wombats?|echidnas?|platypus|kookaburras?|"
                     r"Showgrounds|ute|thongs|Woolworths|Coles|snow|winter|autumn|spring|summer|degrees? Fahrenheit|°F)\b", re.I)
AU_REP = [(r"(\d{1,2}):(\d\d)\s?(am|pm)\b", r"\1.\2 \3"), (r"\b([01]\d|2[0-3]):([0-5]\d)\b", r"\1\2"),
          (r"(\d)\s?mL\b", r"\1 ml"), (r"\bmL\b", "ml"), (r"(\d)\s?L\b", "\\1 ℓ"), (r"\(L\)", "(ℓ)"),
          (r"\b(\d+)c\b", "\\1¢"), (r"mixed numerals?", "mixed number"), (r"column graphs?", "bar graph"),
          (r"\besky\b", "cooler box"), (r"\bfootpath\b", "pavement"), (r"\blollies\b", "sweets"), (r"\blolly\b", "sweet")]
AU_REP = [(re.compile(a), b) for a, b in AU_REP]


def sgify_text(t):
    for a, b in AU_REP:
        t = a.sub(b, t)
    return t


def sgify(it):
    """an AU NAPLAN item in Singapore style; None when it is Australian by nature"""
    allt = " ".join([it["q"], it.get("e", "")] + list(it["c"]))
    if AU_LEAK.search(G.plain(allt)):
        return None
    it = dict(it)
    it["q"], it["e"] = sgify_text(it["q"]), sgify_text(it.get("e", ""))
    it["c"] = [sgify_text(c) for c in it["c"]]
    return it


UK_LEAK = re.compile(r"£|Data Protection Act|Ofcom|Ofsted|NHS|England|Scotland|Wales|\bpence\b|\b\d+p\b|\bUK\b|Britain|British|London|Manchester|mph|miles?\b|\bfeet\b|A level|AS level", re.I)


UK_G = ["Amelia", "Olivia", "Isla", "Freya", "Poppy", "Ava", "Grace", "Maya", "Ruby", "Zara", "Evie"]
UK_B = ["Oliver", "Harry", "George", "Alfie", "Leo", "Jack", "Noah", "Kai", "Mohammed", "Theo"]
SG_G = ["Wei Ling", "Priya", "Siti", "Mei Ling", "Hui Min", "Nurul", "Rachel", "Jia Hui", "Kavya", "Xin Yi", "Farah"]
SG_B = ["Jun Jie", "Ahmad", "Ravi", "Wei Jie", "Daniel", "Hafiz", "Zhi Hao", "Imran", "Marcus", "Kumar"]
UK_NAME = dict(list(zip(UK_G, SG_G)) + list(zip(UK_B, SG_B)))
UK_NAME_RE = re.compile(r"\b(%s)\b" % "|".join(UK_NAME))
AN_RE = re.compile(r"\b([Aa]) (?=[aeio][a-z])")


def ukconv(it):
    """a UK item for O-Level practice: Singapore names; None when it is British by nature"""
    allt = " ".join([it["q"], it.get("e", "")] + list(it["c"]))
    if UK_LEAK.search(G.plain(allt)):
        return None

    def f(s):
        s = UK_NAME_RE.sub(lambda m: UK_NAME[m.group(1)], s)
        return AN_RE.sub(lambda m: m.group(1) + "n ", s)
    it = dict(it)
    it["q"], it["e"] = f(it["q"]), f(it.get("e", ""))
    it["c"] = [f(c) for c in it["c"]]
    return it


def pool(srcs, need, step=8, kmax=64, own=None):
    """G.pool, with a keep-regex as the 4th element of a source and AU sources made Singaporean"""
    G.sandbox()
    got = {s: [] for s in srcs}
    seen = set()
    k = 1
    while True:
        live = [s for s in srcs if not (s[0] == "naplan" and k > 1)]
        with ThreadPoolExecutor(max_workers=max(1, min(8, len(live)))) as ex:
            res = list(ex.map(lambda s: G.harvest(s[:3], range(k, k + (1 if s[0] == "naplan" else step))), live))
        for s, paths in zip(live, res):
            kp = s[3] if len(s) > 3 and s[3] else None
            neg = bool(kp) and kp.startswith("!")
            keep = re.compile(kp[1:] if neg else kp, re.I) if kp else None
            for p in paths:
                u = json.load(open(p))
                for si, st in enumerate(u["sets"]):
                    for it in st["items"]:
                        if s[0] == "ukal" or s[0].startswith("uk-"):
                            it = ukconv(it)
                            if not it:
                                continue
                        if s[0] == "naplan":
                            it = sgify(it)
                            if not it:
                                continue
                        if keep and bool(keep.search(G.plain(it["q"] + " " + " ".join(it["c"])))) == neg:
                            continue
                        if not G.ok_item(it):
                            continue
                        kk = G.key(it)
                        if kk in seen:
                            continue
                        seen.add(kk)
                        got[s].append((si * 5 // len(u["sets"]), it))
        k += step
        tot = sum(len(v) for v in got.values())
        if own and not got.get("own"):
            got["own"] = own_items(own, seen)
            tot = sum(len(v) for v in got.values())
        print("  pool k=%d: %d" % (k - 1, tot), {(s[2] if isinstance(s, tuple) else s): len(v) for s, v in got.items()}, flush=True)
        if tot >= need or k - 1 >= kmax or _stalled(got):
            return got, tot


_LAST = {}


def _stalled(got):
    """stop early when two rounds in a row added nothing"""
    t = sum(len(v) for v in got.values())
    hist = _LAST.setdefault(id(got), [])
    hist.append(t)
    return len(hist) >= 3 and hist[-1] == hist[-3]


def own_items(name, seen, n=900, tries=40000):
    import sg_exam_own
    if ":" in name:
        name, n = name.split(":")[0], int(name.split(":")[1])
    mk = sg_exam_own.MAKERS[name]
    R = random.Random("own:" + name)
    out = []
    tot = sum(w for w, _ in mk)
    for t in range(tries):
        if len(out) >= n:
            break
        lv = R.random()
        r = R.random() * tot
        for w, f in mk:
            r -= w
            if r <= 0:
                break
        try:
            it = f(R, lv)
        except (ValueError, ZeroDivisionError, IndexError):
            continue
        if not it or not G.ok_item(it):
            continue
        kk = G.key(it)
        if kk in seen:
            continue
        seen.add(kk)
        out.append((min(4, int(lv * 5)), it))
    return out


G.own_items = own_items
FAQ_BAD = re.compile(r"worksheet|Year \d|KS\d|[Kk]ey [Ss]tage|National Curriculum|programmes? of study|Primary [1-6]|Secondary [1-4]|JC [12]|syllabus code")
BAD = []


def texts(u, fix):
    body, faq = "", []
    for s in u["src"]:
        p = G.variant(s[:3], 1)
        if not p:
            continue
        x = json.load(open(p))
        if not body:
            body = x["body_html"]
        for f in x["faq"]:
            if not FAQ_BAD.search(f["q"] + f["a"]) and f["q"] not in [g["q"] for g in faq]:
                faq.append(f)
    for a, b in fix:
        body = re.sub(a, b, body)
    return body, faq[:5]


def make(exam, sect, u, sort, dry):
    import sg_exam_units as UN
    sname, url, std0 = UN.SECT[exam][sect]
    ename = UN.EXAM[exam]
    R = random.Random((2600000 if exam == "psle" else 2700000) + 1000 * (list(UN.SECT[exam]).index(sect) + 1) + sort)
    G.TIERS[:] = TIERS[exam]
    got, tot = pool(u["src"], 1150, own=u.get("own"))
    sets, n = G.arrange(got, R)
    if not sets:
        BAD.append((u["slug"], "only %d sets (%d unique)" % (n, tot)))
        print("SHORT", u["slug"], n, tot, flush=True)
        return
    body, faq = texts(u, UN.BODY_FIX)
    title = "%s %s: %s" % (ename, sname, u["title"])
    seo = "%s %s: %s – 1000 Practice Questions with Answers" % (ename, sname, u["title"])
    meta = ("Free %s %s practice: 1000 exam-style questions on %s with answers and explanations, from the basics to %s standard."
            % (ename, sname, u["short"].lower(), ename))
    for t in (title, u["kb"], u["ks"], seo, meta):
        assert "<" not in t, t
    assert len(title) <= 80 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (title, u["kb"], u["ks"])
    unit = {"slug": u["slug"], "title": title, "seo_title": seo, "short_title": u["short"], "domain": u["dom"],
            "standard_code": "%s %s: %s" % (ename, sname, u["dom"]), "standard_url": url,
            "standard_text": u["std"] + " (" + std0 + ")",
            "meta_desc": meta, "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
            "faq": faq, "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    rest = G.plain(body + " " + " ".join(f["q"] + " " + f["a"] for f in faq))
    if G.LEAK.search(rest) or re.search(r"Primary [1-6]|Secondary [1-4]|JC [12]", rest):
        BAD.append((u["slug"], (G.LEAK.findall(rest) + re.findall(r"Primary [1-6]|Secondary [1-4]|JC [12]", rest))[:5]))
    balance(unit["sets"], random.Random("pos:%s%s" % (exam, u["slug"])))
    print(u["slug"], "unique pool", tot, flush=True)
    if dry:
        if os.environ.get("SGDUMP"):
            json.dump(unit, open(os.path.join(os.environ["SGDUMP"], u["slug"] + ".json"), "w"), ensure_ascii=False, indent=0)
        return
    write_unit("sg", exam, sect, unit)


if __name__ == "__main__":
    import sg_exam_units as UN
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    exam, sect, want = args[0], args[1], args[2:]
    us = UN.units(exam, sect)
    for i, u in enumerate(us, 1):
        if not want or u["slug"] in want or str(i) in want:
            make(exam, sect, u, i, dry)
            print("ok", u["slug"], flush=True)
    for b in BAD:
        print("BAD", b)
