# -*- coding: utf-8 -*-
"""Adds the DTZ and Goethe-Zertifikat B1 practice with Spanish, French and Dutch instructions to the other countries
that speak the language (drv.L_B1_CC: mx, ar, be-fr, be-vl) in content/catalog.json."""
import json, os
import drv
import es_b1_catalog, fr_b1_catalog, nl_b1_catalog

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SRC = {"es": es_b1_catalog.SUBJ, "fr": fr_b1_catalog.SUBJ, "nl": nl_b1_catalog.SUBJ}


def main():
    c = json.load(open(CAT))
    for lg, ccs in drv.L_B1_CC.items():
        for CC, rg in ccs:
            f = lambda t: drv.regional(t, rg)
            top = max([s["sort"] for s in c["subjects"] if s["country"] == CC and s["slug"] not in ("dtz", "goethe-zertifikat-b1")] or [0])
            for i, (slug, name, intro, grades) in enumerate(SRC[lg]):
                c["subjects"] = [s for s in c["subjects"] if not (s["country"] == CC and s["slug"] == slug)]
                c["grades"] = [g for g in c["grades"] if not (g["country"] == CC and g.get("subject") == slug)]
                c["subjects"].append({"country": CC, "slug": slug, "name": name, "intro": f(intro), "sort": top + 1 + i})
                n = 0
                for j, (g, gn, gi) in enumerate(grades, 1):
                    if os.path.isdir(os.path.join(ROOT, "content", CC, slug, g)):
                        c["grades"].append({"country": CC, "subject": slug, "slug": g, "name": gn, "intro": f(gi), "sort": j})
                        n += 1
                print("catalog:", CC, slug, n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
