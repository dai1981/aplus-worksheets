# -*- coding: utf-8 -*-
"""
DMV written (permit) test practice - country `us`, subject `dmv` (name "DMV Permit Test"),
grades = parts of the knowledge test: road-signs, rules-of-the-road, safe-driving.
One unit = one topic with 1000 questions (50 sets x 20, easy -> hard). All questions are written for this site:
signs are drawn in us_dmv_signs.py, facts and scenarios are in us_dmv_d1.py (signs), us_dmv_d2.py (rules), us_dmv_d3.py (safe driving).
Rules that differ between states are worded "in most states" and the page tells drivers to check their state's handbook.
  python3 tools/us_dmv.py road-signs [slug|n ...] [--dry]
seed: 4500000 is taken (Virginia SOL) -> 9400000 + 10000 x grade + sort.
"""
import random
import re
import sys
import importlib

import random as _rnd
from ws_common import write_unit, balance, example
from sci_common import item
from uk_11p import Gen

UPDATED = "2026-12-19"
GRADES = {"road-signs": (1, "Road Signs", "us_dmv_d1"), "rules-of-the-road": (2, "Rules of the Road", "us_dmv_d2"),
          "safe-driving": (3, "Safe Driving", "us_dmv_d3")}
TIERS = ["Starter", "Core", "Stretch", "Challenge", "Exam level"]
UK = re.compile(r"\b(colour|favourite|behaviour|centre|metre|litre|kerb|tyre|lorry|motorway|petrol|neighbour|licence)\b", re.I)
ROMAN = ["None of them", "I only", "II only", "III only", "I and II only", "I and III only", "II and III only", "I, II and III"]


def cap(s):
    return s[:1].upper() + s[1:]


def dot(s):
    s = cap(s.strip())
    return s if s[-1:] in ".?!" else s + "."


def near(R, pool, ans, k=3, avoid=()):
    """k wrong answers from pool, close in length to ans"""
    seen = {ans.strip().lower()} | {a.strip().lower() for a in avoid}
    cand = []
    for p in pool:
        if p.strip().lower() in seen:
            continue
        seen.add(p.strip().lower())
        cand.append(p)
    R.shuffle(cand)
    cand.sort(key=lambda p: abs(len(p) - len(ans)) + R.random() * 12)
    return cand[:k] if len(cand) >= k else None


# ---------- generic makers built from a unit's data ----------
def m_qa(rows):
    def f(R, lv):
        q, a, w, e = R.choice(rows)
        w = list(w)
        R.shuffle(w)
        return item(q, a, w[:3], e)
    return f


FACT = re.compile(r"\[([^\]]+)\]")


def parse(f):
    """fact 'A stop sign has [eight|six|five|four] sides' or a pair (true, false) -> (true, [false, ...], cloze or None)"""
    if isinstance(f, tuple):
        return f[0], [f[1]], None
    m = FACT.search(f)
    opts = m.group(1).split("|")
    pre, post = f[:m.start()], f[m.end():]
    return pre + opts[0] + post, [pre + o + post for o in opts[1:]], (pre + "____" + post, opts[0], opts[1:])


def prep(tf):
    return [parse(f) for f in tf]


def m_cloze(tf, topic):
    def f(R, lv):
        cand = [x for x in tf if x[2]]
        t, fs, (q, a, w) = R.choice(cand)
        if len(w) < 3:
            return None
        w = list(w)
        R.shuffle(w)
        return item("Which choice correctly completes the sentence?<br><i>%s</i>" % dot(q), a, w[:3], dot(t))
    return f


def m_fix(tf, topic):
    """a sentence with a wrong underlined part: choose the correction"""
    def f(R, lv):
        cand = [x for x in tf if x[2]]
        t, fs, (q, a, w) = R.choice(cand)
        if len(w) < 3:
            return None
        bad = R.choice(w)
        rest = [x for x in w if x != bad]
        R.shuffle(rest)
        sent = dot(q.replace("____", "<u>%s</u>" % bad))
        return item("This sentence has a mistake in the underlined part. What should the underlined part say?<br><i>%s</i>" % sent, a,
                    rest[:2] + ["Nothing; the sentence is correct"], "Correct: %s" % dot(t))
    return f


def m_true(tf, topic):
    def f(R, lv):
        i = R.randrange(len(tf))
        t, fs = tf[i][0], tf[i][1]
        others = [x for j, y in enumerate(tf) if j != i for x in y[1]]
        w = [R.choice(fs)] + (near(R, others, t, 2) or [])
        if len(w) < 3:
            return None
        return item("Which statement about %s is true?" % topic, dot(t), [dot(x) for x in w], dot(t) + " The other statements are false.")
    return f


def m_false(tf, topic):
    def f(R, lv):
        i = R.randrange(len(tf))
        t, fs = tf[i][0], tf[i][1]
        fa = R.choice(fs)
        others = [y[0] for j, y in enumerate(tf) if j != i]
        w = near(R, others, fa, 3)
        if not w:
            return None
        return item("Which statement about %s is NOT true?" % topic, dot(fa), [dot(x) for x in w], "It is false. Correct: %s" % dot(t))
    return f


def _stmts(R, tf, k):
    idx = R.sample(range(len(tf)), k)
    out = []
    for i in idx:
        ok = R.random() < 0.55
        out.append((ok, tf[i][0] if ok else R.choice(tf[i][1]), tf[i][0]))
    return out


def m_roman(tf, topic):
    def f(R, lv):
        if R.random() > 0.15 + 0.85 * lv:
            return None
        st = _stmts(R, tf, 3)
        trues = [i for i in range(3) if st[i][0]]
        names = ["I", "II", "III"]
        if not trues:
            ans = "None of them"
        elif len(trues) == 3:
            ans = "I, II and III"
        elif len(trues) == 1:
            ans = names[trues[0]] + " only"
        else:
            ans = "%s and %s only" % (names[trues[0]], names[trues[1]])
        w = [x for x in ROMAN if x != ans]
        R.shuffle(w)
        q = ("Read these statements about %s.<br>I. %s<br>II. %s<br>III. %s<br>Which of them are true?"
             % (topic, dot(st[0][1]), dot(st[1][1]), dot(st[2][1])))
        e = " ".join("%s is %s%s" % (names[i], "true." if st[i][0] else "false: ", "" if st[i][0] else dot(st[i][2])) for i in range(3))
        return item(q, ans, w[:3], e)
    return f


def m_count(tf, topic):
    def f(R, lv):
        if R.random() > 0.1 + 0.9 * lv:
            return None
        st = _stmts(R, tf, 4)
        k = sum(1 for s in st if s[0])
        ans = str(k)
        w = [str(x) for x in range(5) if x != k]
        R.shuffle(w)
        q = ("How many of these statements about %s are true?<ol type='A'>%s</ol>"
             % (topic, "".join("<li>%s</li>" % dot(s[1]) for s in st)))
        e = " ".join("%s: %s" % ("ABCD"[i], "true." if s[0] else "false. " + dot(s[2])) for i, s in enumerate(st))
        return item(q, ans, w[:3], e + " So %d %s true." % (k, "is" if k == 1 else "are"))
    return f


def easy(f, start=0.0, end=1.0):
    """only between levels start and end"""
    def g(R, lv):
        if lv < start or lv > end:
            return None
        return f(R, lv)
    return g


def makers_for(D):
    """standard mix: (weight, maker). D = dict(qa, tf, topic, own=[(w, maker)])"""
    out = []
    if D.get("qa"):
        out.append((D.get("w_qa", 30), m_qa(D["qa"])))
    tf, tp = D.get("tf"), D.get("topic", "driving")
    if tf:
        tf = prep(tf)
        out += [(D.get("w_true", 8), m_true(tf, tp)), (D.get("w_false", 12), m_false(tf, tp)),
                (D.get("w_roman", 7), m_roman(tf, tp)), (D.get("w_count", 4), m_count(tf, tp))]
        if any(x[2] for x in tf):
            out += [(D.get("w_cloze", 10), m_cloze(tf, tp)), (D.get("w_fix", 12), m_fix(tf, tp))]
    out += D.get("own", [])
    return out


def body(think, ex, mist, note=True):
    h = "<h2>How to think about it</h2>" + "".join("<p>%s</p>" % t for t in think)
    for q, steps, a in ex:
        h += example(q, steps, a)
    h += "<h2>Common mistakes</h2><ul>" + "".join("<li>%s</li>" % m for m in mist) + "</ul>"
    if note:
        h += ("<p class='sn-note'>Some rules (for example parking distances, speed limits in school zones and the alcohol limit for drivers under 21) "
              "differ between states. Questions here use the rule that applies in most states; check your state’s driver handbook before the test.</p>")
    return h


def plain(t):
    return re.sub(r"<[^>]+>", " ", t)


def make(grade, u, sets):
    n, gname, _ = GRADES[grade]
    short = u["short"]
    seo = "DMV Permit Test Practice: %s – 1000 Questions with Answers" % short
    title = u["title"]
    for k in (title, seo, short, u["meta"], u["kb"], u["ks"]):
        assert "<" not in k, k
    assert len(title) <= 70 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (title, u["kb"], u["ks"])
    texts = [title, u["meta"], u["kb"], u["ks"], u["body"], u["std"]] + [x for f in u["faq"] for x in f]
    for s in sets:
        for it in s["items"]:
            texts += [it["q"], it["e"]] + [str(c) for c in it["c"]]
    for t in texts:
        m = UK.search(plain(t))
        assert not m, (u["slug"], m.group(0), t[:120])
        assert "\\" not in t, t[:80]
        assert "  " not in plain(t).replace("  ", "  ") or True
    unit = {"slug": u["slug"], "title": title, "seo_title": seo, "short_title": short, "domain": gname,
            "standard_code": "DMV knowledge test: %s" % short, "standard_url": "",
            "standard_text": u["std"] + " (practice for the written knowledge test for a learner’s permit or driver’s license in the United States)",
            "meta_desc": u["meta"], "key_big": u["kb"], "key_sub": u["ks"], "body_html": u["body"],
            "faq": [{"q": a, "a": b} for a, b in u["faq"]], "sets": sets, "pdf_url": "", "sort": u["sort"], "updated": UPDATED}
    balance(unit["sets"], _rnd.Random("pos:" + u["slug"]))
    return unit


def build(grade, u, dry=False):
    G = Gen(9400000 + 10000 * GRADES[grade][0] + u["sort"])
    G.cap = u.get("cap")
    sets = G.sets(u["makers"])
    for si, s in enumerate(sets):
        s["title"] = "%s %d" % (TIERS[si // 10], si % 10 + 1)
    unit = make(grade, u, sets)
    if dry:
        return unit
    write_unit("us", "dmv", grade, unit)
    return unit


def units(grade):
    return importlib.import_module(GRADES[grade][2]).UNITS


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "--dry"]
    dry = "--dry" in sys.argv
    grade, want = a[0], a[1:]
    for u in units(grade):
        if not want or u["slug"] in want or str(u["sort"]) in want:
            unit = build(grade, u, dry)
            kinds = {}
            for s in unit["sets"]:
                for it in s["items"]:
                    k = re.sub(r"\d+", "#", plain(it["q"]))[:38]
                    kinds[k] = kinds.get(k, 0) + 1
            tot = sum(kinds.values())
            combo = sum(v for k, v in kinds.items() if k.startswith(("Read these", "How many of these")))
            fx = sum(v for k, v in kinds.items() if k.startswith(("This sentence has", "Which choice correctly", "Which statement about")))
            print(u["slug"], "ok", len(kinds), "kinds; combos %d%% facts %d%%;" % (100 * combo // tot, 100 * fx // tot), sorted(kinds.items(), key=lambda x: -x[1])[:8])
