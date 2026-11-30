# -*- coding: utf-8 -*-
"""catalog.json に Polska / Język angielski の教科と学年を足す（content/pl/english にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "pl", "slug": "english", "name": "Język angielski",
        "intro": "Darmowe karty pracy z angielskiego od klasy 1 do 4 klasy liceum: przy każdym temacie krótkie wyjaśnienie po polsku, 100 zadań online i karta A4 z odpowiedziami.\nDarmowe karty pracy z języka angielskiego dla szkoły podstawowej (klasy 1–8) i liceum (klasy 1–4): gramatyka, słownictwo, czytanie, rozmowy i pisanie, z krótkim wyjaśnieniem po polsku, 100 zadaniami wyboru sprawdzanymi od razu i kartą A4 do wydruku. Tematy są zgodne z podstawą programową (język obcy nowożytny), pomagają przygotować się do egzaminu ósmoklasisty i matury, a szczególną uwagę poświęcają typowym błędom Polaków, takim jak I have 15 years, since i for, przedimki i fałszywi przyjaciele.",
        "sort": 3}
G = [("klasa-1", "Klasa 1", 1, "Angielski w klasie 1: powitania i przedstawianie się, liczby do 20, dni tygodnia, kolory, ubrania, zwierzęta, rodzina, ciało, przybory szkolne, jedzenie, pogoda i pory roku."),
     ("klasa-2", "Klasa 2", 2, "Angielski w klasie 2: liczby do 100, godziny, to be, have got i can, dom, hobby, miasto, zakupy i czytanie krótkich tekstów."),
     ("klasa-3", "Klasa 3", 3, "Angielski w klasie 3: to be i have got, liczba mnoga, a/an i this/that, my, his, her i ’s, present simple z pytaniami i przeczeniami, always i never, can i can’t."),
     ("klasa-4", "Klasa 4", 4, "Angielski w klasie 4: słowa pytające, przyimki czasu i miejsca, godziny i daty, słownictwo o szkole, rodzinie, domu i czasie wolnym, czytanie i dialogi."),
     ("klasa-5", "Klasa 5", 5, "Angielski w klasie 5: present continuous, present simple czy continuous, past simple z was/were i czasownikami regularnymi i nieregularnymi, some i any, stopniowanie, will i going to, zaimki, słownictwo, czytanie i dialogi."),
     ("klasa-6", "Klasa 6", 6, "Angielski w klasie 6: present perfect z since i for, present perfect czy past simple, past continuous, pierwszy okres warunkowy, przysłówki, who i which, czasowniki modalne, słownictwo, czytanie i rozmowy."),
     ("klasa-7", "Klasa 7", 7, "Angielski w klasie 7: present perfect continuous, past perfect, strona bierna, drugi okres warunkowy, mowa zależna, gerund czy bezokolicznik, question tags, fałszywi przyjaciele, słownictwo, czytanie i przetwarzanie tekstu."),
     ("klasa-8", "Klasa 8", 8, "Angielski w klasie 8 przed egzaminem ósmoklasisty: trzeci okres warunkowy, strona bierna we wszystkich czasach, pytania zależne, imiesłowy, spójniki, phrasal verbs, słowotwórstwo, czytanie i e-maile."),
     ("liceum-1", "Liceum, klasa 1", 9, "Angielski w 1 klasie liceum: przegląd czasów, czasowniki modalne w przeszłości, I wish, okresy warunkowe, kolokacje, typowe błędy Polaków, słownictwo, czytanie i styl formalny."),
     ("liceum-2", "Liceum, klasa 2", 10, "Angielski w 2 klasie liceum: future perfect i future continuous, mieszane okresy warunkowe, It’s time i I’d rather, czasowniki relacjonujące, globalizacja i migracja, wyrażenia łączące w rozprawce."),
     ("liceum-3", "Liceum, klasa 3", 11, "Angielski w 3 klasie liceum: inwersja, cleft sentences, strona bierna z reporting verbs, słownictwo gospodarcze, trudniejsze teksty i teksty formalne."),
     ("liceum-4", "Liceum, klasa 4", 12, "Angielski w 4 klasie liceum przed maturą: powtórka czasów i okresów warunkowych, budowa zdania i styl, mowa zależna i strona bierna, słownictwo maturalne, typowe błędy i pisanie na maturze.")]
c = json.load(open(P, encoding="utf-8"))
if not any(s["country"] == "pl" and s["slug"] == "english" for s in c["subjects"]):
    c["subjects"].append(SUBJ)
else:
    c["subjects"] = [SUBJ if (s["country"] == "pl" and s["slug"] == "english") else s for s in c["subjects"]]
have = {g["slug"] for g in c["grades"] if g["country"] == "pl" and g["subject"] == "english"}
base = os.path.join(HERE, "..", "content", "pl", "english")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "pl", "subject": "english", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok", sorted({g["slug"] for g in c["grades"] if g["country"] == "pl" and g["subject"] == "english"}))
