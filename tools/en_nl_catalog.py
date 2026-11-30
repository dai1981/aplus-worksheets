# -*- coding: utf-8 -*-
"""catalog.json に Nederland / Engels の教科と学年を足す（content/nl/english にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "nl", "slug": "english", "name": "Engels",
        "intro": "Gratis werkbladen Engels van groep 5 tot en met klas 6: bij elk onderwerp een korte uitleg in het Nederlands, 100 oefenvragen online en een A4-werkblad met antwoorden.\nGratis werkbladen Engels voor de basisschool (groep 5 tot en met 8), de onderbouw (klas 1 tot en met 3) en de bovenbouw van havo en vwo (klas 4 tot en met 6): grammatica, woordenschat, leesvaardigheid en gesprekken, met een korte uitleg in het Nederlands, 100 meerkeuzevragen die je direct kunt nakijken en een A4-werkblad om te printen. De onderwerpen volgen de kerndoelen moderne vreemde talen (SLO) en het examenprogramma Engelse taal en cultuur havo/vwo, met extra aandacht voor typische fouten van Nederlandstaligen zoals since en for en valse vrienden.",
        "sort": 3}
G = [("groep-5", "Groep 5", 5, "Engels in groep 5: begroeten en jezelf voorstellen, getallen tot 20, dagen, kleuren, kleding, dieren, familie, lichaam, schoolspullen, eten en drinken, het weer en de seizoenen."),
     ("groep-6", "Groep 6", 6, "Engels in groep 6: getallen tot 100, klokkijken, to be, have got en can, het huis, hobby’s, de stad, winkelen en geld en korte teksten lezen."),
     ("groep-7", "Groep 7", 7, "Engels in groep 7: to be en have got, meervoud, a/an en this/that, my, his, her en ’s, de present simple met vragen en ontkenningen, always en never, can en can’t."),
     ("groep-8", "Groep 8", 8, "Engels in groep 8: vraagwoorden, voorzetsels van tijd en plaats, klok en datum, woordenschat over school, familie, huis en vrije tijd, lezen en gesprekken."),
     ("klas-1", "Klas 1", 9, "Engels in klas 1: present continuous, present simple of continuous, past simple met was/were en regelmatige en onregelmatige werkwoorden, some en any, trappen van vergelijking, will en going to, voornaamwoorden, woordenschat, lezen en gesprekken."),
     ("klas-2", "Klas 2", 10, "Engels in klas 2: present perfect met since en for, present perfect of past simple, past continuous, if-zinnen type 1, bijwoorden, who en which, modale werkwoorden, woordenschat, lezen en gesprekken."),
     ("klas-3", "Klas 3", 11, "Engels in klas 3: present perfect continuous, past perfect, passive, if-zinnen type 2, reported speech, gerund of infinitief, question tags, valse vrienden, woordenschat, lezen en mediatie."),
     ("klas-4", "Klas 4 (havo/vwo)", 12, "Engels in klas 4 havo/vwo: if-zinnen type 3, passive in alle tijden, indirecte vragen, deelwoordconstructies, verbindingswoorden, phrasal verbs, woordvorming, leesvaardigheid en formele brieven."),
     ("klas-5", "Klas 5 (havo/vwo)", 13, "Engels in klas 5 havo/vwo: alle tijden, modale werkwoorden in het verleden, I wish, if-zinnen, collocaties, typische fouten van Nederlandstaligen, reporting verbs, leesvaardigheid voor het eindexamen en betogen."),
     ("klas-6", "Klas 6 (vwo)", 14, "Engels in klas 6 vwo: inversie, cleft sentences, passive met reporting verbs, examenwoordenschat, complexe teksten lezen, typische fouten en schrijven voor het eindexamen.")]
c = json.load(open(P, encoding="utf-8"))
if not any(s["country"] == "nl" and s["slug"] == "english" for s in c["subjects"]):
    c["subjects"].append(SUBJ)
else:
    c["subjects"] = [SUBJ if (s["country"] == "nl" and s["slug"] == "english") else s for s in c["subjects"]]
have = {g["slug"] for g in c["grades"] if g["country"] == "nl" and g["subject"] == "english"}
base = os.path.join(HERE, "..", "content", "nl", "english")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "nl", "subject": "english", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok", sorted({g["slug"] for g in c["grades"] if g["country"] == "nl" and g["subject"] == "english"}))
