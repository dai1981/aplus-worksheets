# -*- coding: utf-8 -*-
"""
Malaysia: シンガポールの単元をマレーシアの学年に移す（KSSR Year 1–6、KSSM Form 1–5、STPM Form 6）。
  python3 tools/my_port.py gen SUBJECT [srcGrade …]     SG の生成を sandbox で seed をずらして動かし、VAR/SUBJECT/srcGrade/slug/k.json に保存
  python3 tools/my_port.py build SUBJECT [srcGrade …]   my_common.my_text で直して content/my/SUBJECT/<grade> に書く（--check は書かない）
subject: maths・science・english・computer-science。srcGrade は SG の学年（primary-4、secondary-2、jc-1 …）。
maths: Primary N → Year N、Secondary N → Form N、JC 1 → Form 5（Additional Mathematics）、JC 2 → Form 6（STPM）
science: Primary 3–6 → Year 3–6、Secondary 1–2 → Form 1–2、Secondary 3–4 → Form 4–5（Physics・Chemistry・Biology）
english: Primary N → Year N、Secondary N → Form N、JC 1 → Form 5、JC 2 → Form 6（MUET）
computer-science: Secondary 3–4 → Form 4–5
"""
import glob
import importlib
import json
import os
import random
import re
import shutil
import subprocess
import sys
import my_common as N
import ie_math as M
from ws_common import write_unit, balance

SB, ROOT = M.SB, M.ROOT
VAR = os.path.join(SB, "myvar")
P = ["primary-%d" % i for i in range(1, 7)]
S = ["secondary-%d" % i for i in range(1, 5)]


def _files(pat):
    return [[os.path.basename(f)] for f in sorted(glob.glob(os.path.join(ROOT, "tools", pat)))]


def _short(g):
    k, n = g.split("-")
    return {"primary": "p", "secondary": "s"}[k] + n


def _maths_jobs(g):
    if g.startswith("jc"):
        n = int(g[-1])
        return [["sg_jc.py", u[2]] for u in importlib.import_module("sg_jc").UNITS if u[0] == n]
    return _files("gen_sg_maths_%s_*.py" % _short(g))


CONF = {
    "maths": dict(jobs=_maths_jobs, src=P + S + ["jc-1", "jc-2"], name="Maths", sgsubj="maths",
                  gmap=dict([(p, "year-%d" % (i + 1)) for i, p in enumerate(P)] + [(s, "form-%d" % (i + 1)) for i, s in enumerate(S)] + [("jc-1", "form-5"), ("jc-2", "form-6")]),
                  skip={"primary-5/discount-gst-and-interest", "primary-1/money"}),
    "science": dict(jobs=lambda g: _files("gen_sg_science_%s_*.py" % _short(g)), src=P[2:] + S, name="Science", sgsubj="science",
                    gmap=dict([(p, "year-%d" % (i + 3)) for i, p in enumerate(P[2:])] + [("secondary-1", "form-1"), ("secondary-2", "form-2"), ("secondary-3", "form-4"), ("secondary-4", "form-5")]),
                    skip=set()),
    "english": dict(jobs=lambda g: [["sg_gp.py", g]] if g.startswith("jc") else [["sg_eng.py", g]], src=P + S + ["jc-1", "jc-2"], name="English", sgsubj="english",
                    gmap=dict([(p, "year-%d" % (i + 1)) for i, p in enumerate(P)] + [(s, "form-%d" % (i + 1)) for i, s in enumerate(S)] + [("jc-1", "form-5"), ("jc-2", "form-6")]),
                    skip=set()),
    "computer-science": dict(jobs=lambda g: [["sg_cs.py", g]], src=S[2:], name="Computer Science", sgsubj="computer-science",
                             gmap={"secondary-3": "form-4", "secondary-4": "form-5"}, skip={"secondary-3/ethics-law-and-society"}),
    # KSSM Science Form 3 (no Singapore equivalent): matching UK KS3/KS4 science units
    "science3": dict(jobs=lambda g: [[f] for f in F3], src=["uk"], name="Science", sgsubj="science", write="science",
                     outglob="content/uk/science/*/*.json", gmap={"uk": "form-3"}, skip=set()),
}
F3 = ["gen_uk_science_y11_homeostasis_and_hormones.py", "gen_uk_science_y8_breathing_and_gas_exchange.py", "gen_uk_science_y10_organisation_and_enzymes.py",
      "gen_uk_science_y9_reactivity_and_extraction.py", "gen_uk_science_y9_exothermic_and_endothermic_reactions.py", "gen_uk_science_y8_electricity.py",
      "gen_uk_science_y8_magnetism_and_electromagnets.py", "gen_uk_science_y8_energy_and_power.py", "gen_uk_science_y10_atomic_structure_and_radioactivity.py",
      "gen_uk_science_y9_gravity_and_space.py"]
URL = "https://bpk.moe.gov.my/"
URL_STPM = "https://www.mpm.edu.my/"


def num(g):
    return int(g.split("-")[1])


def curr_name(subj, g, dom):
    n, form = num(g), g.startswith("form")
    if subj == "maths":
        if not form:
            return "KSSR Mathematics (Revised 2017), Year %d" % n
        return {5: "KSSM Additional Mathematics, Form 5", 6: "STPM Mathematics (T)"}.get(n, "KSSM Mathematics, Form %d" % n)
    if subj == "science":
        if not form:
            return "KSSR Science (Revised 2017), Year %d" % n
        return "KSSM %s, Form %d" % (dom if n >= 4 else "Science", n)
    if subj == "english":
        if not form:
            return "KSSR English Language (Revised 2017), Year %d" % n
        return "MUET" if n == 6 else "KSSM English Language, Form %d" % n
    return "KSSM Computer Science, Form %d" % n


def code_of(subj, g, dom):
    c = curr_name(subj, g, dom)
    c = re.sub(r",? (?:Year|Form) \d$", "", c)
    if dom in c:
        return "%s · %s" % (c, N.gname(g))
    return "%s · %s · %s" % (c, N.gname(g), dom) if g != "form-6" else "%s · %s" % (c, dom)


def outdir(subj, g):
    return os.path.join(SB, "content", "sg", CONF[subj]["sgsubj"], g)


def gen_job(subj, g, job, k):
    od = outdir(subj, g)
    os.makedirs(od, exist_ok=True)
    pat = os.path.join(SB, CONF[subj]["outglob"]) if CONF[subj].get("outglob") else os.path.join(od, "*.json")
    r = None
    for t in range(6):
        before = {f: os.path.getmtime(f) for f in glob.glob(pat)}
        r = subprocess.run(["python3", os.path.join(SB, "run_shift.py"), "my%d-%s" % (k + 10 * t, "-".join(job)), os.path.join(SB, "tools", job[0])] + job[1:],
                           cwd=os.path.join(SB, "tools"), capture_output=True, text=True, timeout=3000)
        new = [f for f in glob.glob(pat) if before.get(f) != os.path.getmtime(f)]
        if r.returncode == 0 or len(new) > 1:
            for f in new:
                slug = os.path.basename(f)[:-5]
                d = os.path.join(VAR, subj, g, slug)
                os.makedirs(d, exist_ok=True)
                json.dump(job if len(new) == 1 or len(job) > 1 else job + [slug], open(os.path.join(d, "job.json"), "w"))
                dst = os.path.join(d, "%d.json" % k)
                if not os.path.exists(dst):
                    shutil.copy(f, dst)
            if r.returncode == 0:
                return
    print("cannot run %s %s: %s" % (subj, job, (r.stderr or "")[-300:]), flush=True)


def refresh_sandbox():
    """新しく足した tools のファイルも sandbox に symlink する"""
    M.sandbox()
    for f in glob.glob(os.path.join(ROOT, "tools", "*")):
        d = os.path.join(SB, "tools", os.path.basename(f))
        if not os.path.lexists(d) and os.path.isfile(f):
            os.symlink(f, d)
    open(os.path.join(SB, "run_shift.py"), "w").write(M.RUN_SHIFT.replace("sys.argv = [path]", "sys.argv = [path] + sys.argv[3:]"))


def gen(subj, gs):
    refresh_sandbox()
    for g in gs:
        for job in CONF[subj]["jobs"](g):
            gen_job(subj, g, job, 0)
            print("gen", subj, g, job, flush=True)


def variant(subj, g, slug, k):
    f = os.path.join(VAR, subj, g, slug, "%d.json" % k)
    if not os.path.exists(f):
        job = json.load(open(os.path.join(VAR, subj, g, slug, "job.json")))
        gen_job(subj, g, job, k)
    return json.load(open(f)) if os.path.exists(f) else None


def conv_item(it):
    it = N.swap_item(it, SUBJ[0] == "maths")
    if N.orig_bad(it):
        return None
    x = dict(it)
    x["q"], x["e"] = N.my_text(it["q"]), N.my_text(it["e"])
    x["c"] = [N.my_text(c) for c in it["c"]]
    return None if N.item_bad(x) else x


def key_of(x):
    return re.sub(r"\s+", " ", x["q"]).strip() + "|" + x["c"][x["a"]]   # 問題文と正解で見る


ISSUES = []
SUBJ = [None]


def build_unit(subj, sg, slug):
    g = CONF[subj]["gmap"][sg]
    SUBJ[0] = subj
    base = variant(subj, sg, slug, 0)
    later = lambda si: {key_of(c) for st in base["sets"][si + 1:] for it in st["items"] for c in [conv_item(it)] if c}
    sets, seen = [], set()
    for si, st in enumerate(base["sets"]):
        items, k = [], 0
        while len(items) < 20 and k < 12:
            src = base if k == 0 else variant(subj, sg, slug, k)
            k += 1
            if src is None:
                continue
            for it in src["sets"][si]["items"]:
                x = conv_item(it)
                if x and key_of(x) not in seen and len(items) < 20:
                    seen.add(key_of(x))
                    items.append(x)
        for relax in (False, True):
            if len(items) < 20:
                lt = later(si)
                for kk in range(k):
                    v = base if kk == 0 else variant(subj, sg, slug, kk)
                    for sj in list(range(si + 1, 5)) + list(range(0, si)):
                        for it in (v["sets"][sj]["items"] if v else []):
                            x = conv_item(it)
                            if x and key_of(x) not in seen and (key_of(x) not in lt or relax) and len(items) < 20:
                                seen.add(key_of(x))
                                items.append(x)
        if len(items) < 20:
            ISSUES.append("%s %s/%s set %d: only %d items" % (subj, sg, slug, si + 1, len(items)))
            return None
        sets.append({"title": N.fix_title(st["title"]), "items": items})
    balance(sets, random.Random("my|" + subj + "|" + slug))
    f = N.my_text
    short = N.fix_title(base["short_title"])
    short = short[:1].upper() + short[1:]
    dom = N.fix_title(base.get("domain", "") or CONF[subj]["name"])
    std = re.sub(r"\s*\([^()]*\)\.?\s*$", "", N.fix_std(base["standard_text"])).rstrip(".")
    sj = CONF[subj]["name"] if not (subj == "science" and num(g) >= 4 and g.startswith("form")) else dom
    gn = N.gname(g)
    gg = lambda t: N.fix_text(f(t))
    faq = [{"q": gg(x["q"]), "a": gg(x["a"])} for x in base["faq"]]
    faq = [x for x in faq if not N.leak(x["q"] + " " + x["a"])]
    body, removed = N.clean_body(f(base["body_html"]))
    meta = gg(base["meta_desc"])
    if N.leak(meta) or re.search(r"Singapore|MOE|PSLE|Year \d|GCSE", base["meta_desc"]):
        meta = "Free %s %s worksheets on %s: %s. 100 practice questions with answers and a printable worksheet." % (
            gn, sj if subj != "maths" else "maths", re.sub(r"\b([A-Z])([a-z]+)\b", lambda m: m.group(1).lower() + m.group(2), short) if not short[:2].isupper() else short,
            ", ".join(s_["title"][0].lower() + s_["title"][1:] for s_ in sets[:4]))
    title = N.fix_title(base["title"])
    title = re.sub(r"\b(Primary|Secondary) \d\b", gn, title)
    u = {
        "slug": slug, "title": title,
        "seo_title": "%s – %s %s Worksheets with Answers (Malaysia)" % (short, gn, sj),
        "short_title": short, "domain": dom, "standard_code": code_of(CONF[subj].get("write", subj), g, dom), "standard_url": URL_STPM if g == "form-6" else URL,
        "standard_text": "%s (summary; %s)." % (std, curr_name(CONF[subj].get("write", subj), g, dom)),
        "meta_desc": meta, "key_big": gg(base["key_big"]), "key_sub": gg(base["key_sub"]),
        "body_html": body, "faq": faq,
        "sets": sets, "pdf_url": "", "sort": 0, "updated": N.UPDATED,
    }
    bad = []
    plain = lambda h: len(re.sub(r"<svg.*?</svg>|<[^>]*>", "", h, flags=re.S))
    if removed > 5 or plain(body) < 0.6 * plain(f(base["body_html"])):
        bad.append(("body removed", removed))
    if not faq:
        bad.append(("faq", "none left"))
    for kk in ("title", "short_title", "meta_desc", "key_big", "key_sub", "body_html", "standard_text", "seo_title", "domain"):
        if N.leak(u[kk]):
            bad.append((kk, N.leak(u[kk])))
    if bad:
        ISSUES.append("%s %s/%s text: %s" % (subj, sg, slug, bad))
        return None
    return u, base.get("sort", 0)


def pence(x):
    """UK money -> ringgit and sen (science3: electricity costs; UK tariffs of 24p–30p per kWh are close to Malaysian ones in sen)"""
    if isinstance(x, str):
        x = re.sub(r"£(\d+(?:\.\d\d)?)", r"RM\1", x)
        return re.sub(r"(\d+(?:\.\d+)?)p\b", r"\1 sen", x)
    if isinstance(x, list):
        return [pence(v) for v in x]
    if isinstance(x, dict):
        return {k: pence(v) for k, v in x.items()}
    return x


def build(subj, gs, check=False):
    N.GMAP.clear()
    N.GMAP.update(CONF[subj]["gmap"])
    out = {}
    for sg in gs:
        for d in sorted(glob.glob(os.path.join(VAR, subj, sg, "*"))):
            slug = os.path.basename(d)
            if "%s/%s" % (sg, slug) in CONF[subj]["skip"]:
                continue
            r = build_unit(subj, sg, slug)
            if r:
                out.setdefault(CONF[subj]["gmap"][sg], []).append((sg, r))
        print("built", subj, sg, sum(1 for x in out.get(CONF[subj]["gmap"][sg], []) if x[0] == sg), flush=True)
    if not check:
        for g, rs in out.items():
            rs.sort(key=lambda x: (gs.index(x[0]), x[1][1]))
            for i, (_sg, (u, _s)) in enumerate(rs, 1):
                if subj == "science3":
                    u = pence(u)
                u["sort"] = i
                write_unit("my", CONF[subj].get("write", subj), g, u)
    for s in ISSUES:
        print("ISSUE", s)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--check"]
    cmd, subj = args[0], args[1]
    gs = args[2:] or list(CONF[subj]["src"])
    if cmd == "gen":
        gen(subj, gs)
    else:
        build(subj, gs, "--check" in sys.argv)
