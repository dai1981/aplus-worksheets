# -*- coding: utf-8 -*-
"""catalog.json に Indonesia / Bahasa Indonesia の教科と学年を足す（content/id/bahasa-indonesia にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "id", "slug": "bahasa-indonesia", "name": "Bahasa Indonesia",
        "intro": "Penjelasan singkat, 100 soal latihan dengan koreksi langsung, dan lembar kerja siap cetak, dari Kelas 1 sampai Kelas 12.\nLatihan soal Bahasa Indonesia dengan kunci jawaban: huruf dan suku kata, imbuhan, kata baku, huruf kapital dan tanda baca, kalimat, majas, pantun, puisi, serta teks deskripsi, narasi, prosedur, berita, eksposisi, ulasan, diskusi, cerpen, hikayat, negosiasi, debat, karya ilmiah, editorial, dan sejarah sastra. Setiap materi berisi penjelasan singkat, 100 soal latihan, dan lembar kerja A4, sesuai Capaian Pembelajaran Bahasa Indonesia Kurikulum Merdeka.",
        "sort": 0}
INTRO = {
    1: "Bahasa Indonesia Kelas 1: huruf vokal dan konsonan, suku kata, huruf kapital dan tanda titik, kosakata di sekitar, dan ungkapan santun.",
    2: "Bahasa Indonesia Kelas 2: kata benda, kata kerja, dan kata sifat, lawan kata, tanda baca, kata tanya, dan dongeng Nusantara.",
    3: "Bahasa Indonesia Kelas 3: imbuhan me- dan ber-, kata ulang, sinonim, serta kalimat perintah, ajakan, dan larangan.",
    4: "Bahasa Indonesia Kelas 4: kata baku, penulisan di dan ke, huruf kapital, ide pokok dan kalimat utama, serta pantun.",
    5: "Bahasa Indonesia Kelas 5: subjek, predikat, objek, dan keterangan, kata hubung, majas, teks eksplanasi, dan wawancara.",
    6: "Bahasa Indonesia Kelas 6: kalimat langsung dan tidak langsung, fakta dan opini, iklan dan teks persuasi, imbuhan pe-an dan ke-an, serta puisi.",
    7: "Bahasa Indonesia Kelas 7: teks deskripsi, teks narasi dan cerita fantasi, teks prosedur, pantun, syair, dan gurindam, serta ejaan dan tanda baca.",
    8: "Bahasa Indonesia Kelas 8: teks berita, teks eksposisi, kalimat majemuk, teks ulasan, dan pidato persuasif.",
    9: "Bahasa Indonesia Kelas 9: teks laporan percobaan, teks tanggapan, teks diskusi, cerpen dan unsur intrinsik, serta kata serapan.",
    10: "Bahasa Indonesia Kelas 10 SMA: laporan hasil observasi, anekdot, hikayat, negosiasi, debat, biografi, serta majas dan puisi.",
    11: "Bahasa Indonesia Kelas 11 SMA: teks eksplanasi, ceramah, proposal, karya ilmiah, resensi, drama, dan kalimat efektif.",
    12: "Bahasa Indonesia Kelas 12 SMA: surat lamaran, novel sejarah, angkatan sastra, editorial, penalaran, kritik dan esai, serta kata baku dan penyuntingan.",
}
c = json.load(open(P, encoding="utf-8"))
if any(s["country"] == "id" and s["slug"] == "bahasa-indonesia" for s in c["subjects"]):
    c["subjects"] = [SUBJ if (s["country"] == "id" and s["slug"] == "bahasa-indonesia") else s for s in c["subjects"]]
else:
    c["subjects"].append(SUBJ)
have = {g["slug"] for g in c["grades"] if g["country"] == "id" and g["subject"] == "bahasa-indonesia"}
base = os.path.join(HERE, "..", "content", "id", "bahasa-indonesia")
for n in range(1, 13):
    slug = "kelas-%d" % n
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "id", "subject": "bahasa-indonesia", "slug": slug, "name": "Kelas %d" % n, "intro": INTRO[n], "sort": n})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok")
