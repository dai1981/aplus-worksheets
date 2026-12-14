# -*- coding: utf-8 -*-
"""catalog.json に Sverige / Svenska の教科と学年を足す（content/se/svenska にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "se", "slug": "svenska", "name": "Svenska",
        "intro": "Kort förklaring, 100 övningsfrågor med direkt rättning och ett arbetsblad att skriva ut, från årskurs 1 till 9.\nArbetsblad i svenska med facit: stavning, grammatik och ordklasser, satsdelar och skiljetecken, ordkunskap, texttyper, berättande och argumenterande texter, källkritik, lyrik, litteratur och svenskans historia. Till varje område en kort förklaring, 100 övningsfrågor och ett utskrivbart A4-blad, enligt kursplanen i svenska (Lgr22).",
        "sort": 0}
INTRO = {
    1: "Svenska årskurs 1: ljud och bokstäver, vokaler och konsonanter, rim, stor bokstav och punkt samt alfabetet.",
    2: "Svenska årskurs 2: en eller ett, plural, dubbelteckning, motsatsord och synonymer samt sammansatta ord.",
    3: "Svenska årskurs 3: ordklasser, nutid och dåtid, skiljetecken, sagor och fabler samt faktatexter.",
    4: "Svenska årskurs 4: substantivets former, komparation, sj- och tj-ljud, och eller att samt dialog och citattecken.",
    5: "Svenska årskurs 5: pronomen, starka och svaga verb, tempus, texttyper och bildspråk.",
    6: "Svenska årskurs 6: satsdelar, huvudsats och bisats, kommatering, sambandsord och argumenterande text.",
    7: "Svenska årskurs 7: de tio ordklasserna, berättarperspektiv och berättarteknik, källkritik, ordbildning och lyrik.",
    8: "Svenska årskurs 8: indirekt objekt och predikatsfyllnad, retorik och stilfigurer, lånord, novellen och dramaturgi samt debattartiklar.",
    9: "Svenska årskurs 9: svensk litteraturhistoria, svenskans historia, språk i Sverige och Norden, språkriktighet och utredande text.",
}
c = json.load(open(P, encoding="utf-8"))
if any(s["country"] == "se" and s["slug"] == "svenska" for s in c["subjects"]):
    c["subjects"] = [SUBJ if (s["country"] == "se" and s["slug"] == "svenska") else s for s in c["subjects"]]
else:
    c["subjects"].append(SUBJ)
have = {g["slug"] for g in c["grades"] if g["country"] == "se" and g["subject"] == "svenska"}
base = os.path.join(HERE, "..", "content", "se", "svenska")
for n in range(1, 10):
    slug = "arskurs-%d" % n
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "se", "subject": "svenska", "slug": slug, "name": "Årskurs %d" % n, "intro": INTRO[n], "sort": n})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok")
