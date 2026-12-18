# -*- coding: utf-8 -*-
"""
Australia (Queensland and Western Australia): QCE and WACE practice, same engine as the VCE one (au_vce_exam).
  python3 tools/au_state_exam.py qce|wace mathematical-methods [slug|n …] [--dry]
Units: au_state_exam_units.py (renamed VCE and HSC units). Variants from 1401 (QCE) and 1701 (WACE); own makers are
registered again under q_/w_ names so they give other questions. seed: 3200000 (QCE) or 3300000 (WACE) + 1000 × course + sort.

(VCE docstring follows)
Australia (Victoria): VCE practice, 1000 questions per unit (50 sets × 20, Units 1 and 2 basics → VCE exam level).
country `au`, subject `vce` (name "VCE"), grade = the VCE study:
  general-mathematics, mathematical-methods, specialist-mathematics, biology, chemistry, physics

  python3 tools/au_vce_exam.py mathematical-methods [slug|n …] [--dry]

Same engine and Australian wording as the HSC practice (au_hsc_exam: sandbox, seed-shifted variants, 50 sets by level);
variants are numbered from 1101 so the questions differ from the HSC ones. Units are in au_vce_exam_units.py, own makers in
au_vce_exam_own.py (recursion, time series, matrices, regression, confidence intervals; v-names give the HSC makers new seeds).
seed: 3100000 + 1000 × study + sort.
"""
import json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import au_hsc_exam as H
from ws_common import write_unit, balance

G = H.G
CONF = {"qce": dict(name="QCE", off=1400, seed=3200000, pre="q_", basics="Units 1 and 2 basics", std="QCE"),
        "wace": dict(name="WACE", off=1700, seed=3300000, pre="w_", basics="Units 1 and 2 basics", std="WACE")}
ST = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] in CONF else "qce"
C = CONF[ST]
H.OFF = C["off"]
UPDATED = "2026-12-18"
G.LEAK = re.compile(G.LEAK.pattern[:-1] + r"|HSC|NESA|New South Wales|NSW|VCE|VCAA)")
NOT_HSC0 = H.NOT_HSC
NOT_INF = re.compile(NOT_HSC0.pattern.replace("|H₀|H0|H₁|H1|hypothesis|significance level|critical region", ""))
import uk_gcse_own, au_vce_exam_own
uk_gcse_own.MAKERS.update(au_vce_exam_own.MAKERS)
for k in ("organic", "organic2", "inorganic"):
    uk_gcse_own.MAKERS["v" + k] = uk_gcse_own.MAKERS[k]
for k in list(uk_gcse_own.MAKERS):
    uk_gcse_own.MAKERS[C["pre"] + k] = uk_gcse_own.MAKERS[k]
H.BODY_FIX = [(r"\bA[ -]level\b", C["name"]), (r"\bAS level\b", "Units 1 and 2"), (r"\bYear 13\b", "Year 12"), (r"\bGCSE\b", "Year 10"),
              (r"\bKS[34]\b", "Years 7–10"), (r"\b[Kk]ey [Ss]tage [34]\b", "Years 7–10"), (r"\bClass 11\b", "Year 11"), (r"\bClass 12\b", "Year 12")]
BAD = []


def make(sect, u, sort, dry):
    import au_state_exam_units as UN
    H.SUBJ[0] = sect
    u = dict(u)
    if u.get("own"):
        u["own"] = C["pre"] + u["own"]
    H.NOT_HSC = NOT_INF if u["slug"] == "statistical-inference" else NOT_HSC0
    sname, url, std0 = UN.SECT[ST][sect]
    R = random.Random(C["seed"] + 1000 * (list(UN.SECT[ST]).index(sect) + 1) + sort)
    if u["src"]:
        got, tot = G.pool(u["src"], 1150, own=u.get("own"))
    else:
        got = {"own": G.own_items(u["own"], set(), n=int(u["own"].split(":")[1]), tries=80000)}
        tot = len(got["own"])
    sets, n = G.arrange(got, R)
    if not sets:
        BAD.append((u["slug"], "only %d sets (%d unique)" % (n, tot)))
        print("SHORT", u["slug"], n, tot, flush=True)
        return
    if u["src"]:
        body, faq = H.texts(u)
    else:
        body, faq = u["body"], u["faq"]
    short = re.sub(r"^Unit \d: ", "", u["short"])
    N = C["name"]
    title = "%s %s: %s" % (N, sname, re.sub(r"^Unit \d: ", "", u["title"]))
    seo = "%s %s: %s – 1000 Exam Practice Questions with Answers" % (N, sname, short)
    meta = ("Free %s %s practice: 1000 exam-style questions on %s with answers and explanations, from Units 1 and 2 basics to %s exam standard."
            % (N, sname, short[0].lower() + short[1:], N))
    for t in (title, u["kb"], u["ks"], seo, meta):
        assert "<" not in t, t
    assert len(title) <= 100 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (title, len(u["kb"]), len(u["ks"]))
    unit = {"slug": u["slug"], "title": title, "seo_title": seo, "short_title": short, "domain": u["dom"],
            "standard_code": "%s %s: %s" % (N, sname, u["dom"].split(":")[0]), "standard_url": url,
            "standard_text": u["std"] + " (" + std0 + ")",
            "meta_desc": meta, "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
            "faq": faq, "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    lk = G.LEAK.findall(G.plain(body + " " + " ".join(f["q"] + " " + f["a"] for f in faq)))
    if lk:
        BAD.append((u["slug"], lk[:5]))
    balance(unit["sets"], random.Random("pos:" + ST + sect + u["slug"]))
    print(u["slug"], "unique pool", tot, flush=True)
    if dry:
        if os.environ.get("VCEDUMP"):
            json.dump(unit, open(os.path.join(os.environ["VCEDUMP"], u["slug"] + ".json"), "w"), ensure_ascii=False, indent=0)
        return
    write_unit("au", ST, sect, unit)


if __name__ == "__main__":
    import au_state_exam_units as UN
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[2:] if a != "--dry"]
    sect, want = args[0], args[1:]
    for i, u in enumerate(UN.units(ST, sect), 1):
        if not want or u["slug"] in want or str(i) in want:
            make(sect, u, i, dry)
            print("ok", u["slug"], flush=True)
    for b in BAD:
        print("BAD", b)
