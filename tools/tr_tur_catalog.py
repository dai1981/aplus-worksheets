# -*- coding: utf-8 -*-
"""catalog.json に Türkiye / Türkçe の教科と学年を足す（content/tr/turkce にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "tr", "slug": "turkce", "name": "Türkçe",
        "intro": "1. sınıftan 8. sınıfa kadar kısa konu anlatımı, anında düzeltilen 100 soru ve yazdırılabilir çalışma kâğıtları.\nCevaplı Türkçe çalışma kâğıtları: harfler ve heceler, büyük harf ve noktalama, eş ve zıt anlamlı kelimeler, kök ve ek, isim, sıfat, zamir, zarf, fiil ve kipler, deyimler ve atasözleri, söz sanatları, metin türleri, fiilimsiler, cümlenin ögeleri ve yazım kuralları. Her konuda kısa bir anlatım, 100 soru ve A4 çalışma kâğıdı vardır; Türkiye Yüzyılı Maarif Modeli Türkçe Dersi Öğretim Programı’na uygundur.",
        "sort": 0}
INTRO = {
    1: "1. sınıf Türkçe: harfler ve sesler, heceler, alfabe sırası, büyük harf ve nokta, kelimeler ve nezaket ifadeleri.",
    2: "2. sınıf Türkçe: eş anlamlı ve zıt anlamlı kelimeler, çoğul eki, noktalama işaretleri ve soru kelimeleri.",
    3: "3. sınıf Türkçe: eş sesli kelimeler, kök ve ek, ‘de’, ‘ki’ ve ‘mi’nin yazımı, hikâye unsurları, büyük harf ve kesme işareti.",
    4: "4. sınıf Türkçe: isimler, sıfatlar, fiiller ve zamanlar, gerçek, mecaz ve terim anlam, konu, ana fikir ve başlık.",
    5: "5. sınıf Türkçe: yapım ve çekim ekleri, deyimler, atasözleri, zamirler ve ses olayları.",
    6: "6. sınıf Türkçe: isim ve sıfat tamlamaları, zarflar, edat, bağlaç ve ünlem, söz sanatları ve metin türleri.",
    7: "7. sınıf Türkçe: fiillerde anlam, haber ve dilek kipleri, ek-fiil ve birleşik zamanlar, anlatım bozuklukları.",
    8: "8. sınıf Türkçe (LGS): fiilimsiler, cümlenin ögeleri, fiilde çatı, cümle türleri ve yazım kuralları.",
}
c = json.load(open(P, encoding="utf-8"))
if any(s["country"] == "tr" and s["slug"] == "turkce" for s in c["subjects"]):
    c["subjects"] = [SUBJ if (s["country"] == "tr" and s["slug"] == "turkce") else s for s in c["subjects"]]
else:
    c["subjects"].append(SUBJ)
have = {g["slug"] for g in c["grades"] if g["country"] == "tr" and g["subject"] == "turkce"}
base = os.path.join(HERE, "..", "content", "tr", "turkce")
for n in range(1, 9):
    slug = "%d-sinif" % n
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "tr", "subject": "turkce", "slug": slug, "name": "%d. Sınıf" % n, "intro": INTRO[n], "sort": n})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok")
