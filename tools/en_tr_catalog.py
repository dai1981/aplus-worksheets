# -*- coding: utf-8 -*-
"""catalog.json に Türkiye / İngilizce の教科と学年を足す（content/tr/english にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "tr", "slug": "english", "name": "İngilizce",
        "intro": "Her konuda kısa bir Türkçe açıklama, anında düzeltilen 100 soru ve yazdırılabilir bir çalışma kâğıdı var; 2. sınıftan 12. sınıfa kadar.\n2. sınıftan 12. sınıfa kadar cevaplı İngilizce çalışma kâğıtları: her konuda Türkçe kısa bir açıklama, dil bilgisi, kelime bilgisi, okuma ve iletişim üzerine anında düzeltilen 100 çoktan seçmeli soru ve A4 boyutunda yazdırılabilir bir çalışma kâğıdı bulunur. Konular Türkiye Yüzyılı Maarif Modeli İngilizce Dersi Öğretim Programı’na (temel eğitim ve ortaöğretim) uygundur; sınıfta alıştırma yapmak, evde tekrar etmek ve LGS ile YKS-YDT’ye hazırlanmak için kullanılabilir.",
        "sort": 3}
G = [("2-sinif", "Selamlaşma ve tanışma, 1’den 20’ye kadar sayılar ve günler, renkler ve giysiler, hayvanlar, aile ve vücut."),
     ("3-sinif", "Okul eşyaları ve dersler, yiyecek ve içecekler, hava durumu ve mevsimler, 100’e kadar sayılar ve saatler."),
     ("4-sinif", "be fiili, have got ve can, ev ve odalar, hobiler, şehir ve ulaşım, alışveriş ve para."),
     ("5-sinif", "Şahıs zamirleri ve be, have got, çoğul, a/an ve this/that, soru kelimeleri, kısa metinler okuma ve günlük diyaloglar."),
     ("6-sinif", "İyelik ve ’s, present simple (olumlu, olumsuz, soru), sıklık zarfları, can, edatlar, saat ve tarihler, kelime bilgisi ve okuma."),
     ("7-sinif", "Present continuous, simple past (be, düzenli ve düzensiz fiiller, did), some ve any, comparative ve superlative, gelecek zaman, zamirler, kelime bilgisi, okuma ve diyaloglar."),
     ("8-sinif", "LGS için: present perfect, since ve for, past continuous, type 1 koşul, zarflar, relative clauses, modal verbs, passive, okuma ve diyaloglar."),
     ("9-sinif", "Present perfect continuous, past perfect, type 2 ve 3 koşul, dolaylı anlatım, gerund ve infinitive, question tags, passive, participles, bağlaçlar, phrasal verbs, yanıltıcı kelimeler ve resmî mektuplar."),
     ("10-sinif", "Zamanların tekrarı, geçmişte modal, I wish, karma koşul, future perfect, It’s time ve had better, aktarma fiilleri, collocations, sık yapılan hatalar, tartışmacı metinler ve kompozisyon bağlaçları."),
     ("11-sinif", "Devrik cümle, vurgulu cümleler, görüş fiilleriyle passive, ekonomi kelimeleri, zor metinler, resmî metinler ve tartışma."),
     ("12-sinif", "YKS-YDT hazırlığı: zamanlar ve koşul cümleleri, cümle yapısı, dolaylı anlatım ve passive, sınav kelimeleri, kaçınılacak hatalar, yazma ve aracılık.")]
c = json.load(open(P, encoding="utf-8"))
if not any(s["country"] == "tr" and s["slug"] == "english" for s in c["subjects"]):
    c["subjects"].append(SUBJ)
else:
    c["subjects"] = [SUBJ if (s["country"] == "tr" and s["slug"] == "english") else s for s in c["subjects"]]
have = {g["slug"] for g in c["grades"] if g["country"] == "tr" and g["subject"] == "english"}
base = os.path.join(HERE, "..", "content", "tr", "english")
for slug, intro in G:
    n = int(slug.split("-")[0])
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "tr", "subject": "english", "slug": slug, "name": "%d. Sınıf" % n,
                            "intro": "%d. sınıf İngilizce: %s" % (n, intro), "sort": n})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok", sorted({g["slug"] for g in c["grades"] if g["country"] == "tr" and g["subject"] == "english"}))
