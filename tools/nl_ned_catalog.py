# -*- coding: utf-8 -*-
"""catalog.json に Nederland / Nederlands の教科と学年を足す（content/nl/nederlands にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "nl", "slug": "nederlands", "name": "Nederlands",
        "intro": "Korte uitleg, 100 oefenvragen met directe feedback en een werkblad om te printen, van groep 3 tot klas 3.\nWerkbladen Nederlands met antwoorden: spelling en werkwoordspelling, grammatica en zinsontleding, woordenschat, begrijpend lezen, schrijven en literatuur. Bij elk onderwerp een korte uitleg, 100 oefenvragen en een printbaar werkblad (A4). Passend bij de kerndoelen Nederlands (SLO).",
        "sort": 0}
INTRO = {
    "groep-3": "Nederlands groep 3: klanken en letters, klankgroepen, rijmen, de of het, en hoofdletters en punten – met korte zinnen en veel plaatjes.",
    "groep-4": "Nederlands groep 4: het alfabet en het woordenboek, meervoud, verkleinwoorden, ei of ij, au of ou, en tegenstellingen en synoniemen.",
    "groep-5": "Nederlands groep 5: woordsoorten, persoonsvorm en onderwerp, open en gesloten klankgroepen, samenstellingen en werkwoorden in de tegenwoordige tijd.",
    "groep-6": "Nederlands groep 6: werkwoorden in de verleden tijd, het voltooid deelwoord, persoonsvorm, onderwerp en gezegde, directe rede en spreekwoorden.",
    "groep-7": "Nederlands groep 7: lijdend en meewerkend voorwerp, verwijswoorden, signaalwoorden, tekstsoorten en tekstdoelen, en d of t.",
    "groep-8": "Nederlands groep 8: werkwoordspelling op een rij, hoofdzinnen en bijzinnen, beeldspraak, feit en mening, en voor- en achtervoegsels – voorbereiding op de doorstroomtoets.",
    "klas-1": "Nederlands klas 1: woordsoorten en voornaamwoorden, zinsontleding, trema, koppelteken en hoofdletters, vertelperspectief en kernzinnen.",
    "klas-2": "Nederlands klas 2: lastige werkwoordsvormen, het naamwoordelijk gezegde, de komma en andere leestekens, poëzie en betogen met drogredenen.",
    "klas-3": "Nederlands klas 3: literatuurgeschiedenis, stijl en register, tekststructuren, de formele brief en e-mail, en taalvariatie en leenwoorden.",
}
ORDER = ["groep-%d" % n for n in range(3, 9)] + ["klas-%d" % n for n in range(1, 4)]
c = json.load(open(P, encoding="utf-8"))
if any(s["country"] == "nl" and s["slug"] == "nederlands" for s in c["subjects"]):
    c["subjects"] = [SUBJ if (s["country"] == "nl" and s["slug"] == "nederlands") else s for s in c["subjects"]]
else:
    c["subjects"].append(SUBJ)
have = {g["slug"] for g in c["grades"] if g["country"] == "nl" and g["subject"] == "nederlands"}
base = os.path.join(HERE, "..", "content", "nl", "nederlands")
for i, slug in enumerate(ORDER):
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        name = ("Groep " if slug.startswith("groep") else "Klas ") + slug.split("-")[1]
        c["grades"].append({"country": "nl", "subject": "nederlands", "slug": slug, "name": name, "intro": INTRO[slug], "sort": i + 3 if slug.startswith("groep") else 8 + int(slug[-1])})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok")
