# -*- coding: utf-8 -*-
"""Adds the DTZ and Goethe-Zertifikat B1 practice with Polish instructions (country pl) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC = "pl"
SUBJ = [
    ("dtz", "Egzamin DTZ z niemieckiego (Deutsch-Test für Zuwanderer)",
     "Przygotowanie do egzaminu z niemieckiego dla imigrantów (DTZ, A2–B1) z objaśnieniami po polsku: czytanie tablic, ogłoszeń, komunikatów i listów, "
     "Sprachbausteine, gramatyka i słownictwo oraz gotowe zwroty do pisania i mówienia. Zadania są po niemiecku, jak na egzaminie. 1000 pytań z odpowiedziami w każdym temacie.",
     [("czytanie", "Czytanie", "Tablice i informatory, ogłoszenia, komunikaty i listy: 1000 pytań z czytania po niemiecku w każdym temacie, z objaśnieniami po polsku, od łatwych do poziomu egzaminu."),
      ("sprachbausteine-gramatyka-i-slownictwo", "Sprachbausteine, gramatyka i słownictwo",
       "Luki w listach, czasowniki i czasy, szyk zdania i spójniki, rodzajniki, przyimki i przymiotniki, słownictwo codzienne: 1000 pytań w każdym temacie."),
      ("pisanie-i-mowienie", "Pisanie i mówienie", "Pisanie listów i e-maili, codzienne zwroty, wspólne planowanie i dyskusja: 1000 pytań w każdym temacie.")]),
    ("goethe-zertifikat-b1", "Goethe-Zertifikat B1 (niemiecki)",
     "Przygotowanie do egzaminu Goethe-Zertifikat B1 z niemieckiego z objaśnieniami po polsku: pięć części modułu czytania, gramatyka i słownictwo B1 oraz gotowe zwroty "
     "do pisania i mówienia. Zadania są po niemiecku, jak na egzaminie. 1000 pytań z odpowiedziami w każdym temacie.",
     [("czytanie", "Czytanie", "Części 1–5: blogi i e-maile, artykuły prasowe, ogłoszenia, opinie i zasady oraz test mieszany: 1000 pytań w każdej części."),
      ("gramatyka", "Gramatyka", "Perfekt i Präteritum, zdania podrzędne i spójniki, zdania względne, strona bierna i Konjunktiv II, czasowniki z przyimkami, przymiotniki i przyimki: 1000 pytań w każdym temacie."),
      ("slownictwo", "Słownictwo", "Mieszkanie, zakupy i czas wolny; praca, urzędy i zdrowie; stałe wyrażenia i słowotwórstwo: 1000 pytań w każdym temacie."),
      ("pisanie-i-mowienie", "Pisanie i mówienie", "E-maile i listy, wspólne planowanie, prezentacja i dyskusja: 1000 pytań w każdym temacie.")]),
]


def main():
    c = json.load(open(CAT))
    top = max([s["sort"] for s in c["subjects"] if s["country"] == CC and s["slug"] not in ("dtz", "goethe-zertifikat-b1")] or [0])
    for i, (slug, name, intro, grades) in enumerate(SUBJ):
        c["subjects"] = [s for s in c["subjects"] if not (s["country"] == CC and s["slug"] == slug)]
        c["grades"] = [g for g in c["grades"] if not (g["country"] == CC and g.get("subject") == slug)]
        c["subjects"].append({"country": CC, "slug": slug, "name": name, "intro": intro, "sort": top + 1 + i})
        n = 0
        for j, (g, gn, gi) in enumerate(grades, 1):
            if os.path.isdir(os.path.join(ROOT, "content", CC, slug, g)):
                c["grades"].append({"country": CC, "subject": slug, "slug": g, "name": gn, "intro": gi, "sort": j})
                n += 1
        print("catalog:", CC, slug, n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
