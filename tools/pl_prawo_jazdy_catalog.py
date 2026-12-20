# -*- coding: utf-8 -*-
"""Adds the Polish driving theory test (pl/prawo-jazdy) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "pl", "prawo-jazdy", "Prawo jazdy", 7
INTRO = ("Pytania do ćwiczeń przed egzaminem teoretycznym na prawo jazdy kategorii B: znaki i sygnały, przepisy ruchu drogowego, kierowca i bezpieczeństwo. "
         "Pytania własne, nie z oficjalnej bazy pytań. 1000 pytań w każdym temacie, z odpowiedziami i wyjaśnieniami.")
GRADES = [
    ("znaki-i-sygnaly", "Znaki i sygnały drogowe", "Znaki ostrzegawcze, zakazu i nakazu, informacyjne i tabliczki, sygnały świetlne, policjant i linie na jezdni: 1000 pytań w każdym temacie, od podstaw do poziomu egzaminu."),
    ("przepisy-ruchu-drogowego", "Przepisy ruchu drogowego", "Pierwszeństwo i skrzyżowania, prędkość i odstępy, wyprzedzanie i autostrada, zatrzymanie i postój: 1000 pytań w każdym temacie."),
    ("kierowca-i-bezpieczenstwo", "Kierowca i bezpieczeństwo", "Prawo jazdy, punkty i mandaty, alkohol i telefon, pierwsza pomoc, światła, pogoda i holowanie: 1000 pytań w każdym temacie."),
]


def main():
    c = json.load(open(CAT))
    c["subjects"] = [s for s in c["subjects"] if not (s["country"] == CC and s["slug"] == SLUG)]
    c["grades"] = [g for g in c["grades"] if not (g["country"] == CC and g.get("subject") == SLUG)]
    c["subjects"].append({"country": CC, "slug": SLUG, "name": NAME, "intro": INTRO, "sort": SORT})
    n = 0
    for i, (g, gn, gi) in enumerate(GRADES, 1):
        if os.path.isdir(os.path.join(ROOT, "content", CC, SLUG, g)):
            c["grades"].append({"country": CC, "subject": SLUG, "slug": g, "name": gn, "intro": gi, "sort": i})
            n += 1
    print("catalog:", CC, SLUG, n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
