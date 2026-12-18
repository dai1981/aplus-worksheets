# -*- coding: utf-8 -*-
"""catalog.json entries for Alberta (country ca-ab): the country, math and its grades (from content/ca-ab)."""
import glob, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ab_port as A

ROOT = os.path.abspath(os.path.join(HERE, ".."))
P = os.path.join(ROOT, "content", "catalog.json")
c = json.load(open(P))
c["countries"] = [x for x in c["countries"] if x["code"] != "ca-ab"] + [{
    "code": "ca-ab", "name": "Alberta, Canada", "lang": "en-CA", "hreflang": "en-ca", "paper": "letter",
    "standard": "Alberta Mathematics Curriculum (K–12)",
    "intro": "Free printable math worksheets and online practice that follow the Alberta math curriculum, from Kindergarten to Mathematics 31. "
             "Short lessons, 100 practice questions per topic and answer keys.", "sort": 39}]
c["subjects"] = [x for x in c["subjects"] if x["country"] != "ca-ab"] + [{
    "country": "ca-ab", "slug": "math", "name": "Math",
    "intro": "Short lessons, 100 practice questions per topic and printable worksheets with answer keys, aligned to the Alberta Mathematics "
             "Kindergarten to Grade 6 curriculum, the Grades 7–9 program of studies and the high school courses Mathematics 10C, 20-1, 30-1, 31, 20-2 and 30-2.",
    "sort": 1}]
PAT = {"grade-6": " Great practice for the Grade 6 PAT.", "grade-9": " Great practice for the Grade 9 PAT.",
       "mathematics-30-1": " Good practice for the Mathematics 30-1 diploma exam.", "mathematics-30-2": " Good practice for the Mathematics 30-2 diploma exam."}
gr = []
for g, (name, sort, _b) in A.GRADES.items():
    us = sorted((json.load(open(f)) for f in glob.glob(os.path.join(ROOT, "content", "ca-ab", "math", g, "*.json"))), key=lambda u: u["sort"])
    if not us:
        continue
    t = [u["short_title"] for u in us]
    t = [" ".join(w if ((sum(ch.isupper() for ch in w) > 1 and "-" not in w) or any(ch.isdigit() for ch in w) or w in ("I", "Venn")) else w.lower() for w in x.split(" ")) for x in t]
    lst = ", ".join(t[:-1]) + " and " + t[-1]
    intro = ("%s math in Alberta: %s." % (name, lst)) if not g.startswith("mathematics-") else "%s: %s." % (name, lst[0].upper() + lst[1:])
    gr.append({"country": "ca-ab", "subject": "math", "slug": g, "name": name, "intro": intro + PAT.get(g, ""), "sort": sort})
c["grades"] = [x for x in c["grades"] if x["country"] != "ca-ab"] + gr
json.dump(c, open(P, "w"), ensure_ascii=False, indent=1)
print(len(gr), "grades")
