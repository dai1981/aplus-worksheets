# -*- coding: utf-8 -*-
"""catalog.json に Vlaanderen / Engels の教科と学年を足す（content/be-vl/english にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "be-vl", "slug": "english", "name": "Engels",
        "intro": "Bij elk onderwerp een korte uitleg, 100 oefenvragen die meteen worden verbeterd en werkbladen om af te drukken, van het 1ste tot het 6de jaar secundair.\nWerkbladen Engels met oplossingen voor het 1ste tot 6de jaar secundair: bij elk onderwerp een korte uitleg in het Nederlands, 100 meerkeuzevragen over grammatica, woordenschat, leesvaardigheid en gesprekken die meteen worden verbeterd, en A4-werkbladen om af te drukken. De onderwerpen volgen de eindtermen Engels van de eerste, tweede en derde graad van het secundair onderwijs in Vlaanderen, om in de klas te oefenen, thuis te herhalen en je voor te bereiden op toetsen en examens.",
        "sort": 3}
INTRO = {
    "secundair-1": "Engels in het 1ste jaar secundair: to be, have got, het meervoud, a/an, my en his, de present simple, always en never, can, vraagwoorden, voorzetsels, de klok, de datum, woordenschat, lezen en dagelijkse gesprekken.",
    "secundair-2": "Engels in het 2de jaar secundair: de present continuous, de past simple, some en any, de trappen van vergelijking, will en going to, voornaamwoorden, woordenschat over eten, kleding en de stad, lezen en gesprekken.",
    "secundair-3": "Engels in het 3de jaar secundair: de present perfect met since en for, de past continuous, if-zinnen type 1, bijwoorden, betrekkelijke bijzinnen, must en have to, woordenschat, lezen en gesprekken aan de telefoon.",
    "secundair-4": "Engels in het 4de jaar secundair: de past perfect, de passive, if-zinnen type 2, reported speech, gerund of infinitief, question tags, valse vrienden, woordenschat over milieu, lezen en mediatie.",
    "secundair-5": "Engels in het 5de jaar secundair: if-zinnen type 3, de passive in alle tijden, deelwoorden, verbindingswoorden, phrasal verbs, woordvorming, formele e-mails, modale werkwoorden in het verleden, I wish en typische fouten.",
    "secundair-6": "Engels in het 6de jaar secundair: future perfect, gemengde if-zinnen, reporting verbs, inversie, cleft sentences, de passive met reporting verbs, woordenschat over economie en globalisering en herhaling voor de examens.",
}
c = json.load(open(P, encoding="utf-8"))
if not any(s["country"] == "be-vl" and s["slug"] == "english" for s in c["subjects"]):
    c["subjects"].append(SUBJ)
else:
    c["subjects"] = [SUBJ if (s["country"] == "be-vl" and s["slug"] == "english") else s for s in c["subjects"]]
have = {g["slug"] for g in c["grades"] if g["country"] == "be-vl" and g["subject"] == "english"}
ORD = {1: "1ste", 2: "2de", 3: "3de", 4: "4de", 5: "5de", 6: "6de"}
base = os.path.join(HERE, "..", "content", "be-vl", "english")
for slug, intro in INTRO.items():
    n = int(slug.split("-")[1])
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "be-vl", "subject": "english", "slug": slug, "name": "%s jaar secundair" % ORD[n], "intro": intro, "sort": 6 + n})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok", sorted({g["slug"] for g in c["grades"] if g["country"] == "be-vl" and g["subject"] == "english"}))
