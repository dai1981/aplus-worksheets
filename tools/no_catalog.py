# -*- coding: utf-8 -*-
"""Norge: catalog.json の国・教科・学年を content/no から作り直す（教科を足したら実行）。  python3 tools/no_catalog.py"""
import glob
import json
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
COUNTRY = {"code": "no", "name": "Norge", "lang": "nb", "hreflang": "nb-no", "paper": "a4", "standard": "LK20",
           "intro": "Gratis arbeidsark etter LK20 i norsk, matematikk, naturfag, engelsk og programmering. Hvert emne har en kort gjennomgang, 100 øvingsoppgaver som rettes med en gang på nett og et arbeidsark med fasit til utskrift.",
           "sort": 37}
SUBJ = {
    "norsk": ("Norsk", 0, "Gratis arbeidsark i norsk fra 1. til 10. trinn: bokstaver og lyder, rettskriving, grammatikk, sjangre, litteratur, nynorsk og språkhistorie. Hvert emne har en kort gjennomgang, 100 øvingsoppgaver som rettes med en gang og et A4-arbeidsark med fasit."),
    "matematikk": ("Matematikk", 1, "Gratis arbeidsark i matematikk fra 1. trinn til videregående: kort gjennomgang, 100 øvingsoppgaver på nett og et A4-arbeidsark med fasit for hvert emne. Følger læreplanen i matematikk (LK20) og passer til repetisjon hjemme og øving i klasserommet."),
    "science": ("Naturfag", 2, "Gratis arbeidsark i naturfag fra 2. trinn til videregående: kropp og helse, natur og miljø, materialer og stoffer, krefter, energi, universet og programfagene biologi, fysikk og kjemi. Hvert emne har en kort gjennomgang, 100 øvingsoppgaver og et arbeidsark med fasit."),
    "english": ("Engelsk", 3, "Gratis arbeidsark i engelsk fra 2. trinn til videregående: grammatikk, ordforråd, leseforståelse og kommunikasjon. Hvert emne har en kort gjennomgang på norsk, 100 øvingsoppgaver som rettes med en gang og et A4-arbeidsark med fasit."),
    "programmering": ("Programmering", 4, "Gratis arbeidsark i programmering for ungdomsskolen (valgfag programmering) og videregående (programmering og modellering X): algoritmer, Python, data, digitale systemer og nettverk. Hvert emne har en kort gjennomgang, 100 øvingsoppgaver og et arbeidsark med fasit."),
}
WORD = {"norsk": "norsk", "matematikk": "matematikk", "science": "naturfag", "english": "engelsk", "programmering": "programmering"}
GRADES = ["%d-trinn" % i for i in range(1, 11)] + ["vg1", "vg2", "vg3"]


def gname(g):
    return ("%s. trinn" % g.split("-")[0]) if g.endswith("trinn") else g.capitalize()


def main():
    p = os.path.join(ROOT, "content", "catalog.json")
    c = json.load(open(p))
    c["countries"] = [x for x in c["countries"] if x["code"] != "no"] + [COUNTRY]
    c["subjects"] = [x for x in c["subjects"] if x["country"] != "no"]
    c["grades"] = [x for x in c["grades"] if x["country"] != "no"]
    for s, (name, sort, intro) in SUBJ.items():
        if not glob.glob(os.path.join(ROOT, "content", "no", s, "*", "*.json")):
            continue
        c["subjects"].append({"country": "no", "slug": s, "name": name, "intro": intro, "sort": sort})
        for i, g in enumerate(GRADES, 1):
            fs = glob.glob(os.path.join(ROOT, "content", "no", s, g, "*.json"))
            if not fs:
                continue
            us = sorted((json.load(open(f)) for f in fs), key=lambda u: u["sort"])
            gi = "%s i %s etter LK20: %s. 100 øvingsoppgaver per emne med fasit, klare til utskrift." % (
                WORD[s].capitalize(), gname(g), ", ".join(u["short_title"] for u in us))
            c["grades"].append({"country": "no", "subject": s, "slug": g, "name": gname(g), "intro": gi, "sort": i})
    json.dump(c, open(p, "w"), ensure_ascii=False, indent=1)
    import no_teoriprove_catalog
    no_teoriprove_catalog.main()
    import no_b1_catalog
    no_b1_catalog.main()


if __name__ == "__main__":
    main()
