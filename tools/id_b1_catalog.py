# -*- coding: utf-8 -*-
"""Adds the DTZ and Goethe-Zertifikat B1 practice with Indonesian instructions (country id) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC = "id"
SUBJ = [
    ("dtz", "DTZ bahasa Jerman (Deutsch-Test für Zuwanderer)",
     "Persiapan ujian bahasa Jerman untuk pendatang baru (DTZ, A2–B1) dengan penjelasan dalam bahasa Indonesia: membaca papan, iklan, pengumuman dan surat, "
     "Sprachbausteine, tata bahasa dan kosakata, ungkapan tetap untuk menulis dan berbicara. Tugasnya dalam bahasa Jerman, seperti di ujian. 1000 soal dengan jawaban per topik.",
     [("membaca", "Membaca", "Papan petunjuk, iklan, pengumuman dan surat: 1000 soal membaca bahasa Jerman per topik dengan penjelasan dalam bahasa Indonesia, dari yang mudah sampai tingkat ujian."),
      ("sprachbausteine-tata-bahasa-dan-kosakata", "Sprachbausteine, tata bahasa dan kosakata",
       "Surat rumpang, kata kerja dan bentuk waktu, susunan kalimat dan kata sambung, kata sandang, kata depan dan kata sifat, kosakata sehari-hari: 1000 soal per topik."),
      ("menulis-dan-berbicara", "Menulis dan berbicara", "Menulis surat dan e-mail, ungkapan sehari-hari, merencanakan dan berdiskusi bersama: 1000 soal per topik.")]),
    ("goethe-zertifikat-b1", "Goethe-Zertifikat B1 (bahasa Jerman)",
     "Persiapan Goethe-Zertifikat B1 bahasa Jerman dengan penjelasan dalam bahasa Indonesia: lima bagian modul membaca, tata bahasa dan kosakata B1, ungkapan tetap "
     "untuk menulis dan berbicara. Tugasnya dalam bahasa Jerman, seperti di ujian. 1000 soal dengan jawaban per topik.",
     [("membaca", "Membaca", "Bagian 1 sampai 5: blog dan e-mail, artikel koran, iklan, pendapat dan aturan, serta tes campuran: 1000 soal per bagian."),
      ("tata-bahasa", "Tata bahasa", "Perfekt dan Präteritum, anak kalimat dan kata sambung, kalimat relatif, pasif dan Konjunktiv II, kata kerja dengan kata depan, kata sifat dan kata depan: 1000 soal per topik."),
      ("kosakata", "Kosakata", "Tempat tinggal, belanja dan waktu luang; pekerjaan, instansi dan kesehatan; gabungan tetap dan pembentukan kata: 1000 soal per topik."),
      ("menulis-dan-berbicara", "Menulis dan berbicara", "E-mail dan surat, merencanakan bersama, presentasi dan diskusi: 1000 soal per topik.")]),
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
