# -*- coding: utf-8 -*-
"""Adds the DTZ and Goethe-Zertifikat B1 practice with Turkish instructions (country tr) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC = "tr"
SUBJ = [
    ("dtz", "DTZ Almanca Sınavı (Deutsch-Test für Zuwanderer)",
     "Göçmenler için Almanca sınavına (DTZ, A2–B1) Türkçe açıklamalı hazırlık: tabela, ilan, duyuru ve mektuplarla okuma, Sprachbausteine, "
     "dil bilgisi ve kelime, yazma ve konuşma için kalıp ifadeler. Alıştırmalar sınavdaki gibi Almanca kalır. Her konuda cevaplı 1000 soru.",
     [("okuma", "Okuma", "Tabela ve panolar, ilanlar, duyurular ve mektuplar: her konuda Türkçe açıklamalı 1000 Almanca okuma sorusu, kolaydan sınav seviyesine."),
      ("dil-yapilari-dil-bilgisi-ve-kelime", "Dil Yapıları, Dil Bilgisi ve Kelime",
       "Mektuplarda boşluk doldurma, fiiller ve zamanlar, cümle yapısı ve bağlaçlar, artikeller, edatlar ve sıfatlar, günlük kelimeler: her konuda 1000 soru."),
      ("yazma-ve-konusma", "Yazma ve Konuşma", "Mektup ve e-posta yazma, günlük kalıp ifadeler, birlikte planlama ve tartışma: her konuda 1000 soru.")]),
    ("goethe-zertifikat-b1", "Goethe-Zertifikat B1 (Almanca)",
     "Goethe-Zertifikat B1 Almanca sınavına Türkçe açıklamalı hazırlık: okuma modülünün beş bölümü, B1 dil bilgisi ve kelime, yazma ve konuşma için "
     "kalıp ifadeler. Alıştırmalar sınavdaki gibi Almanca kalır. Her konuda cevaplı 1000 soru.",
     [("okuma", "Okuma", "1–5. bölüm: blog ve e-postalar, gazete haberleri, ilanlar, görüşler ve kurallar, ayrıca karışık bir test: her bölümde 1000 soru."),
      ("dil-bilgisi", "Dil Bilgisi", "Perfekt ve Präteritum, yan cümleler ve bağlaçlar, ilgi cümleleri, edilgen yapı ve Konjunktiv II, edatlı fiiller, sıfatlar ve edatlar: her konuda 1000 soru."),
      ("kelime", "Kelime", "Konut, alışveriş ve boş zaman; iş, resmî daireler ve sağlık; isim-fiil kalıpları ve kelime türetme: her konuda 1000 soru."),
      ("yazma-ve-konusma", "Yazma ve Konuşma", "E-posta ve mektuplar, birlikte plan yapma, sunum ve tartışma: her konuda 1000 soru.")]),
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
