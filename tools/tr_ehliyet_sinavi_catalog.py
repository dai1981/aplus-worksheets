# -*- coding: utf-8 -*-
"""Adds the Turkish driving licence theory test (tr/ehliyet-sinavi) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "tr", "ehliyet-sinavi", "Ehliyet Sınavı", 7
INTRO = ("B sınıfı ehliyet e-sınavına hazırlık: trafik işaretleri, trafik ve çevre bilgisi, ilk yardım, motor ve araç tekniği, trafik adabı. "
         "Sorular bu site için hazırlanmıştır (MEB’in resmî soruları değildir) ve 2918 sayılı Karayolları Trafik Kanunu’na dayanır; her bölümde 1000 soru, cevap ve açıklama vardır.")
GRADES = [
    ("trafik-isaretleri", "Trafik İşaretleri", "Tehlike uyarı, trafik tanzim, bilgi ve park işaretleri, ışıklı işaretler ve yer işaretlemeleri: her bölümde 1000 soru, kolaydan sınav düzeyine."),
    ("trafik-ve-cevre-bilgisi", "Trafik ve Çevre Bilgisi", "Hız ve takip mesafesi, kavşaklar ve geçiş hakkı, geçme ve otoyol, gece, hava koşulları ve çevre: her bölümde 1000 soru."),
    ("ilk-yardim-motor-ve-trafik-adabi", "İlk Yardım, Motor ve Trafik Adabı", "İlk yardımın temelleri ve uygulamaları, motor ve araç tekniği, sürücü belgesi, alkol ve trafik adabı: her bölümde 1000 soru."),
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
