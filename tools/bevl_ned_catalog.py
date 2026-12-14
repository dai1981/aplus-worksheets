# -*- coding: utf-8 -*-
"""catalog.json に Vlaanderen / Nederlands の教科と学年を足す（content/be-vl/nederlands にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "be-vl", "slug": "nederlands", "name": "Nederlands",
        "intro": "Bij elk onderwerp een korte uitleg, 100 oefenvragen die meteen worden verbeterd en werkbladen om af te drukken, van het 1ste leerjaar tot het 3de jaar secundair.\nWerkbladen Nederlands met oplossingen: spelling en werkwoordspelling, grammatica en zinsontleding, woordenschat, lezen, schrijven en literatuur. Bij elk onderwerp een korte uitleg, 100 meerkeuzevragen die meteen worden verbeterd en A4-werkbladen om af te drukken, passend bij de minimumdoelen en eindtermen Nederlands in Vlaanderen.",
        "sort": 0}
INTRO = {
    "leerjaar-1": "Nederlands in het 1ste leerjaar: klanken en letters, klankgroepen, rijmen, de of het, en hoofdletters en punten – met korte zinnen en veel prenten.",
    "leerjaar-2": "Nederlands in het 2de leerjaar: het alfabet en het woordenboek, meervoud, verkleinwoorden, ei of ij, au of ou, en tegenstellingen en synoniemen.",
    "leerjaar-3": "Nederlands in het 3de leerjaar: woordsoorten, persoonsvorm en onderwerp, open en gesloten klankgroepen, samenstellingen en werkwoorden in de tegenwoordige tijd.",
    "leerjaar-4": "Nederlands in het 4de leerjaar: werkwoorden in de verleden tijd, het voltooid deelwoord, persoonsvorm, onderwerp en gezegde, directe rede en spreekwoorden.",
    "leerjaar-5": "Nederlands in het 5de leerjaar: lijdend en meewerkend voorwerp, verwijswoorden, signaalwoorden, tekstsoorten en tekstdoelen, en d of t.",
    "leerjaar-6": "Nederlands in het 6de leerjaar: werkwoordspelling op een rij, hoofdzinnen en bijzinnen, beeldspraak, feit en mening, en voor- en achtervoegsels.",
    "secundair-1": "Nederlands in het 1ste jaar secundair: woordsoorten en voornaamwoorden, zinsontleding, trema, koppelteken en hoofdletters, vertelperspectief en kernzinnen.",
    "secundair-2": "Nederlands in het 2de jaar secundair: lastige werkwoordsvormen, het naamwoordelijk gezegde, de komma en andere leestekens, poëzie en betogen met drogredenen.",
    "secundair-3": "Nederlands in het 3de jaar secundair: literatuurgeschiedenis, stijl en register, tekststructuren, de formele brief en e-mail, en taalvariatie en leenwoorden.",
}
ORD = {1: "1ste", 2: "2de", 3: "3de", 4: "4de", 5: "5de", 6: "6de"}
c = json.load(open(P, encoding="utf-8"))
if any(s["country"] == "be-vl" and s["slug"] == "nederlands" for s in c["subjects"]):
    c["subjects"] = [SUBJ if (s["country"] == "be-vl" and s["slug"] == "nederlands") else s for s in c["subjects"]]
else:
    c["subjects"].append(SUBJ)
have = {g["slug"] for g in c["grades"] if g["country"] == "be-vl" and g["subject"] == "nederlands"}
base = os.path.join(HERE, "..", "content", "be-vl", "nederlands")
for slug, intro in INTRO.items():
    n = int(slug.split("-")[1])
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        name = ("%s leerjaar" if slug.startswith("leerjaar") else "%s jaar secundair") % ORD[n]
        c["grades"].append({"country": "be-vl", "subject": "nederlands", "slug": slug, "name": name, "intro": intro, "sort": n if slug.startswith("leerjaar") else 6 + n})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok")
