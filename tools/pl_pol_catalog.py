# -*- coding: utf-8 -*-
"""catalog.json に Polska / Język polski の教科と学年を足す（content/pl/polski にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "pl", "slug": "polski", "name": "Język polski",
        "intro": "Bezpłatne karty pracy z języka polskiego dla klas 1–8 szkoły podstawowej: alfabet i sylaby, ortografia (ó i u, rz i ż, ch i h, pisownia nie), części mowy, przypadki, części zdania, zdania złożone, imiesłowy, środki stylistyczne, gatunki literackie, lektury i rozprawka. Przy każdym temacie krótkie wyjaśnienie, 100 pytań online z natychmiastową odpowiedzią i karta A4 z odpowiedziami.",
        "sort": 0}
INTRO = {
    1: "Język polski, klasa 1: alfabet, głoski i sylaby, wielka litera i kropka, wyrazy o przeciwnym znaczeniu i zdrobnienia.",
    2: "Język polski, klasa 2: rzeczownik, czasownik i przymiotnik, liczba pojedyncza i mnoga, wyrazy bliskoznaczne, pisownia ó i u oraz rodzaje zdań.",
    3: "Język polski, klasa 3: pisownia rz i ż, ch i h, wyrazy pokrewne, czasy czasownika oraz list, zaproszenie i ogłoszenie.",
    4: "Język polski, klasa 4: przypadki rzeczownika, stopniowanie przymiotnika, osoba i liczba czasownika, epitet, porównanie i uosobienie, związki frazeologiczne.",
    5: "Język polski, klasa 5: przysłówek, liczebnik, zaimek, podmiot i orzeczenie oraz nieodmienne części mowy.",
    6: "Język polski, klasa 6: części zdania, zdanie pojedyncze i złożone, strona czynna i bierna, tryby czasownika i pisownia nie.",
    7: "Język polski, klasa 7: imiesłowy, słowotwórstwo, rodzaje zdań podrzędnych, rodzaje i gatunki literackie, środki stylistyczne i lektury.",
    8: "Język polski, klasa 8 (egzamin ósmoklasisty): imiesłowowy równoważnik zdania, mowa zależna, zapożyczenia i archaizmy, przecinek i rozprawka.",
}
c = json.load(open(P, encoding="utf-8"))
if any(s["country"] == "pl" and s["slug"] == "polski" for s in c["subjects"]):
    c["subjects"] = [SUBJ if (s["country"] == "pl" and s["slug"] == "polski") else s for s in c["subjects"]]
else:
    c["subjects"].append(SUBJ)
have = {g["slug"] for g in c["grades"] if g["country"] == "pl" and g["subject"] == "polski"}
base = os.path.join(HERE, "..", "content", "pl", "polski")
for n in range(1, 9):
    slug = "klasa-%d" % n
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "pl", "subject": "polski", "slug": slug, "name": "Klasa %d" % n, "intro": INTRO[n], "sort": n})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok")
