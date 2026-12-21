# -*- coding: utf-8 -*-
"""Danmark: catalog.json の国・教科・学年を content/dk から作り直す（教科を足したら実行）。  python3 tools/dk_catalog.py"""
import glob
import json
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
COUNTRY = {"code": "dk", "name": "Danmark", "lang": "da", "hreflang": "da-dk", "paper": "a4", "standard": "Fagplaner",
           "intro": "Gratis arbejdsark efter folkeskolens fagplaner og stx-læreplanerne i dansk, matematik, naturfag, engelsk og programmering. Hvert emne har en kort gennemgang, 100 øvelsesopgaver, der rettes med det samme online, og et arbejdsark med facit til udskrift.",
           "sort": 38}
SUBJ = {
    "dansk": ("Dansk", 0, "Gratis arbejdsark i dansk fra 1. til 9. klasse: bogstaver og lyde, retskrivning, grammatik, genrer, litteratur, retorik og sproghistorie. Hvert emne har en kort gennemgang, 100 øvelsesopgaver, der rettes med det samme, og et A4-arbejdsark med facit."),
    "matematik": ("Matematik", 1, "Gratis arbejdsark i matematik fra 0. klasse til gymnasiet: kort gennemgang, 100 øvelsesopgaver online og et A4-arbejdsark med facit til hvert emne. Følger fagplanen for matematik og læreplanerne for matematik B og A (stx) og passer til repetition derhjemme og øvelse i klassen."),
    "science": ("Naturfag", 2, "Gratis arbejdsark i naturfag fra 1. klasse til gymnasiet: natur/teknologi, fysik/kemi og biologi i folkeskolen og biologi, fysik og kemi B og A i gymnasiet. Hvert emne har en kort gennemgang, 100 øvelsesopgaver og et arbejdsark med facit."),
    "english": ("Engelsk", 3, "Gratis arbejdsark i engelsk fra 1. klasse til gymnasiet: grammatik, ordforråd, læseforståelse og kommunikation. Hvert emne har en kort gennemgang på dansk, 100 øvelsesopgaver, der rettes med det samme, og et A4-arbejdsark med facit."),
    "programmering": ("Programmering", 4, "Gratis arbejdsark i programmering til udskolingen (valgfaget teknologiforståelse) og gymnasiet (informatik C): algoritmer, Python, data, digitale systemer og netværk. Hvert emne har en kort gennemgang, 100 øvelsesopgaver og et arbejdsark med facit."),
}
WORD = {"dansk": "dansk", "matematik": "matematik", "science": "naturfag", "english": "engelsk", "programmering": "programmering"}
GRADES = ["%d-klasse" % i for i in range(0, 10)] + ["1g", "2g", "3g"]


def gname(g):
    return ("%s. klasse" % g.split("-")[0]) if g.endswith("klasse") else "%s.g" % g[0]


def main():
    p = os.path.join(ROOT, "content", "catalog.json")
    c = json.load(open(p))
    c["countries"] = [x for x in c["countries"] if x["code"] != "dk"] + [COUNTRY]
    c["subjects"] = [x for x in c["subjects"] if x["country"] != "dk"]
    c["grades"] = [x for x in c["grades"] if x["country"] != "dk"]
    for s, (name, sort, intro) in SUBJ.items():
        if not glob.glob(os.path.join(ROOT, "content", "dk", s, "*", "*.json")):
            continue
        c["subjects"].append({"country": "dk", "slug": s, "name": name, "intro": intro, "sort": sort})
        for i, g in enumerate(GRADES):
            fs = glob.glob(os.path.join(ROOT, "content", "dk", s, g, "*.json"))
            if not fs:
                continue
            us = sorted((json.load(open(f)) for f in fs), key=lambda u: u["sort"])
            gi = "%s i %s: %s. 100 øvelsesopgaver pr. emne med facit, klar til udskrift." % (
                WORD[s].capitalize(), gname(g), ", ".join(u["short_title"] for u in us))
            c["grades"].append({"country": "dk", "subject": s, "slug": g, "name": gname(g), "intro": gi, "sort": i})
    json.dump(c, open(p, "w"), ensure_ascii=False, indent=1)
    import dk_teoriproeve_catalog
    dk_teoriproeve_catalog.main()


if __name__ == "__main__":
    main()
