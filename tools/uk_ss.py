# -*- coding: utf-8 -*-
"""
UK History and Geography (National Curriculum in England: history and geography programmes of study, KS2–KS3).
  Units: uk_hi_year_N.py / uk_geo_year_N.py UNITS() -> [unit(...)] (us_ss_common / tx_own H: three tables, a mixed set, true/false).
  The same guard as us_ss: the right answer is never clearly the longest choice.
  python3 uk_ss.py history year-4 [slug|n ...]      seed: 3200000 (history) / 3300000 (geography) + 1000 * year + sort
British spelling (colour, centre, civilisation); American spellings are refused.
"""
import re
import sys
import importlib
import tx_own
from tx_own import esc, ok_text
import us_ss
from us_ss import SK, long_ok
from sci_common import Unit, lesson
from ws_common import write_unit

UPDATED = "2026-12-16"
tx_own.BAD = re.compile(r"NGSS|\bGrade \d|[Kk]indergarten|[Mm]iddle school|[Hh]igh school|\bcolor|\bcenter\b|\bcenters\b|behavior|favorite|kilometer|centimeter|millimeter|\d meters?\b|\bliter\b|\bcivilization|\borganiz|\brecogniz|\bcriticiz|\brealiz|\bspecializ|\bharbor|\bneighbor|\blabor\b|\bhonor|\bdefense\b|\bmold\b|\bplow|[Ff]all \(autumn\)")
TOPICS = {"ancient-civilisations", "britain-before-1066", "medieval-britain", "early-modern-britain", "industry-and-empire",
          "the-twentieth-century", "locational-knowledge", "physical-geography", "human-geography", "map-skills"}
tx_own.TOPICS = TOPICS
us_ss.tx_own.TOPICS = TOPICS

SUBJ = {
    "history": dict(base=3200000, mod="uk_hi_", name="History", url="https://www.gov.uk/government/publications/national-curriculum-in-england-history-programmes-of-study",
                    dom={"B": "British history", "W": "Ancient and world history", "L": "Local and thematic history"}),
    "geography": dict(base=3300000, mod="uk_geo_", name="Geography", url="https://www.gov.uk/government/publications/national-curriculum-in-england-geography-programmes-of-study",
                      dom={"L": "Locational knowledge", "P": "Place knowledge", "Y": "Physical geography", "U": "Human geography", "S": "Geographical skills and fieldwork"}),
}


def ks(year):
    n = int(year.split("-")[1])
    return "KS1" if n <= 2 else "KS2" if n <= 6 else "KS3"


def build(subj, year, u, sort):
    cf = SUBJ[subj]
    U_ = Unit(cf["base"] + 1000 * int(year.split("-")[1]) + sort)
    sets = U_.sets(u["sets"](SK(U_.R)))
    for s in sets:
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [esc(c) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
            assert long_ok(x), (u["slug"], x["q"], x["c"])
    exs = [(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = lesson(esc(u["think"]), exs, [esc(m) for m in u["mist"]])
    faq = [(esc(q), esc(a)) for q, a in u["faq"]]
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in faq):
        ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s, s
    assert len(u["title"]) <= 60 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    lab = "Year " + year.split("-")[1]
    domain = cf["dom"][u["dom"]]
    k = ks(year)
    std = u["std"] + " (summary of the National Curriculum in England: %s programmes of study, %s: %s)" % (cf["name"].lower(), k, u["code"])
    short = u["short"] if u["short"][1:2].isupper() else u["short"][:1].lower() + u["short"][1:]
    meta = "Free %s %s worksheets on %s: %s. 100 practice questions with answers." % (lab, cf["name"].lower(), short, u["what"])
    seo = "%s %s: %s Worksheets (%s)" % (lab, cf["name"], u["title"], k)
    if len(seo) > 95:
        seo = "%s %s: %s Worksheets" % (lab, cf["name"], u["short"])
    unit = {
        "slug": u["slug"], "title": u["title"], "seo_title": seo, "short_title": u["short"],
        "domain": domain, "standard_code": "%s %s: %s" % (k, cf["name"], domain), "standard_url": cf["url"], "standard_text": std,
        "meta_desc": meta, "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
        "faq": [{"q": q, "a": a} for q, a in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    }
    write_unit("uk", subj, year, unit)


def units(subj, year):
    return importlib.import_module(SUBJ[subj]["mod"] + year.replace("-", "_")).UNITS()


def main():
    subj, year = sys.argv[1], sys.argv[2]
    only = sys.argv[3:]
    for i, u in enumerate(units(subj, year)):
        if only and u["slug"] not in only and str(i + 1) not in only:
            continue
        build(subj, year, u, i + 1)
        print("wrote", subj, year, u["slug"])


if __name__ == "__main__":
    import uk_ss
    uk_ss.main()
