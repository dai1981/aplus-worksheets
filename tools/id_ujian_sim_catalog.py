# -*- coding: utf-8 -*-
"""Adds the Indonesian SIM theory test (id/ujian-sim) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "id", "ujian-sim", "Ujian Teori SIM", 7
INTRO = ("Latihan ujian teori SIM A: rambu, marka, dan lampu lalu lintas, aturan berlalu lintas, konsentrasi, cuaca, sabuk keselamatan, dan kecelakaan. "
         "Soal buatan situs ini (bukan soal resmi Korlantas Polri) berdasarkan UU No. 22 Tahun 2009; tiap bagian 1000 soal dengan jawaban dan pembahasan.")
GRADES = [
    ("rambu-dan-marka", "Rambu, Marka, dan Lampu Lalu Lintas", "Rambu peringatan, rambu larangan, rambu perintah dan petunjuk, lampu lalu lintas dan marka: tiap bagian 1000 soal, dari dasar sampai tingkat ujian."),
    ("aturan-berlalu-lintas", "Aturan Berlalu Lintas", "Kecepatan dan jarak aman, persimpangan dan hak utama, mendahului dan jalan tol, berhenti dan parkir: tiap bagian 1000 soal."),
    ("keselamatan-dan-pengemudi", "Keselamatan dan Pengemudi", "SIM dan surat kendaraan, alkohol-kantuk-ponsel, cuaca-malam-perawatan, sabuk keselamatan dan kecelakaan: tiap bagian 1000 soal."),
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
