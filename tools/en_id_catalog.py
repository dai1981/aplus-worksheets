# -*- coding: utf-8 -*-
"""catalog.json に Indonesia / Bahasa Inggris の教科と学年を足す（content/id/english にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "id", "slug": "english", "name": "Bahasa Inggris",
        "intro": "Setiap materi berisi penjelasan singkat, 100 soal yang langsung bisa diperiksa, dan lembar kerja untuk dicetak, dari Kelas 3 SD sampai Kelas 12 SMA.\nLatihan soal Bahasa Inggris dengan kunci jawaban dari Kelas 3 SD sampai Kelas 12 SMA: setiap materi punya penjelasan singkat dalam bahasa Indonesia, 100 soal pilihan ganda tentang tata bahasa, kosakata, membaca, dan komunikasi yang langsung bisa diperiksa, serta lembar kerja A4 untuk dicetak. Materinya mengikuti Capaian Pembelajaran Bahasa Inggris Kurikulum Merdeka (Fase B sampai Fase F) dan cocok untuk latihan di kelas, mengulang di rumah, serta persiapan ujian sekolah, TKA, dan UTBK-SNBT.",
        "sort": 3}
G = [("kelas-3", "Kelas 3", 3, "Bahasa Inggris Kelas 3 SD (Fase B): kata dan kalimat pertama – menyapa dan berkenalan, angka 1 sampai 20, warna, pakaian, hewan, keluarga, dan tubuh. Banyak gambar dan soal yang sangat pendek."),
     ("kelas-4", "Kelas 4", 4, "Bahasa Inggris Kelas 4 SD (Fase B): alat sekolah dan mata pelajaran, makanan dan minuman, cuaca dan musim, angka sampai 100, dan menyebutkan jam. Latihan kosakata dengan soal pendek."),
     ("kelas-5", "Kelas 5", 5, "Bahasa Inggris Kelas 5 SD (Fase C): kata kerja be, have got, dan can, ruangan dan perabot, hobi, tempat di kota dan kendaraan, serta berbelanja dan harga."),
     ("kelas-6", "Kelas 6", 6, "Bahasa Inggris Kelas 6 SD (Fase C): kata ganti dan be, have got, kata benda jamak, a/an dan this/that, kata tanya, membaca teks pendek, dan percakapan sehari-hari."),
     ("kelas-7", "Kelas 7", 7, "Bahasa Inggris Kelas 7 SMP (Fase D): kata kepemilikan dan ’s, present simple dalam kalimat positif, negatif, dan tanya, kata keterangan frekuensi, can, kata depan, jam dan tanggal, kosakata sekolah dan keluarga, serta membaca."),
     ("kelas-8", "Kelas 8", 8, "Bahasa Inggris Kelas 8 SMP (Fase D): present continuous, past simple (be, kata kerja beraturan dan tidak beraturan, did), some dan any, comparative dan superlative, masa depan, kata ganti, kosakata, membaca, dan percakapan sesuai situasi."),
     ("kelas-9", "Kelas 9", 9, "Bahasa Inggris Kelas 9 SMP (Fase D): present perfect dengan since dan for, present perfect atau past simple, past continuous, conditional tipe 1, kata keterangan, relative clause, modal verb, kalimat pasif, membaca, dan percakapan – persiapan ujian akhir SMP."),
     ("kelas-10", "Kelas 10", 10, "Bahasa Inggris Kelas 10 SMA (Fase E): present perfect continuous, past perfect, conditional tipe 2 dan 3, reported speech, V-ing dan to V, question tag, pasif dalam semua tense, participle, kata penghubung, phrasal verb, pembentukan kata, membaca, dan surat resmi."),
     ("kelas-11", "Kelas 11", 11, "Bahasa Inggris Kelas 11 SMA (Fase F): ulangan tense, modal + have V3, I wish, conditional dan mixed conditional, future perfect, It’s time dan had better, reporting verb, collocation, kesalahan yang sering terjadi, membaca teks argumentasi, dan kata penghubung."),
     ("kelas-12", "Kelas 12", 12, "Bahasa Inggris Kelas 12 SMA (Fase F): inversion, cleft sentence, pasif “dikatakan bahwa”, kosakata ekonomi dan masyarakat, teks yang sulit, serta persiapan TKA dan UTBK-SNBT untuk tata bahasa, kosakata, kesalahan yang harus dihindari, dan menulis.")]
c = json.load(open(P, encoding="utf-8"))
if not any(s["country"] == "id" and s["slug"] == "english" for s in c["subjects"]):
    c["subjects"].append(SUBJ)
else:
    c["subjects"] = [SUBJ if (s["country"] == "id" and s["slug"] == "english") else s for s in c["subjects"]]
have = {g["slug"] for g in c["grades"] if g["country"] == "id" and g["subject"] == "english"}
base = os.path.join(HERE, "..", "content", "id", "english")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "id", "subject": "english", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok", sorted({g["slug"] for g in c["grades"] if g["country"] == "id" and g["subject"] == "english"}))
