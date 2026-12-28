## Pesta yang selalu berisi lima puluh orang
Di sebuah pesta setiap menit lima orang datang dan lima orang pulang. Jumlah tamunya tetap, tetapi orangnya terus berganti. Fotonya terlihat diam. Itulah **kesetimbangan dinamis**: reaksi tidak berhenti, hanya laju maju dan laju balik sama besar.

!fn 0 8 0 10 1 2 4+6*exp(-0.7*x) 6-6*exp(-0.7*x) .A,6,4.09 .B,6,5.91 | Konsentrasi pereaksi (A) dan hasil (B) terhadap waktu. Mendatar, tetapi tidak sama besar.

Yang sama besar adalah **lajunya**, bukan konsentrasinya.

## Pertama: seberapa cepat
v = k[A]ᵐ[B]ⁿ. Pangkatnya tidak bisa dibaca dari koefisien. Harus dari percobaan.

::: Menentukan orde
? Percobaan 1: [A] 0,1; [B] 0,1; v = 2. Percobaan 2: [A] 0,2; [B] 0,1; v = 8. Percobaan 3: [A] 0,2; [B] 0,2; v = 16.
1 → 2: [A] dua kali, laju empat kali, jadi m = 2.
2 → 3: [B] dua kali, laju dua kali, jadi n = 1.
= v = k[A]²[B], orde total 3
:::

Trik: cari pasangan percobaan yang hanya **satu** konsentrasinya berubah.

| Orde | [A] dua kali → laju | Grafik v terhadap [A] |
| 0 | tetap | mendatar |
| 1 | 2 kali | lurus dari nol |
| 2 | 4 kali | melengkung ke atas |

## Kedua: seberapa jauh
Kc besar (misalnya 10¹⁰): hampir seluruhnya menjadi hasil. Kc kecil: hampir tidak bereaksi. Kc **tidak** berkata apa-apa tentang kecepatan.

::: Menghitung Kc dengan tabel
? 1 mol H₂ dan 1 mol I₂ dalam 1 L. Saat setimbang ada 1,6 mol HI. H₂ + I₂ ⇌ 2HI.
HI terbentuk 1,6, jadi H₂ dan I₂ masing-masing berkurang 0,8.
Sisa masing-masing 0,2.
Kc = 1,6² : (0,2 × 0,2) = 2,56 : 0,04 = 64.
= 64
:::

Padatan dan cairan murni tidak ditulis. Volumenya masuk ke dalam konsentrasi, jangan lupa membagi.

**Qc** dihitung dengan rumus yang sama sebelum setimbang. Q < K → ke kanan. Q > K → ke kiri.

## Ketiga: Le Chatelier
Sistem melawan gangguan, tetapi tidak menghapusnya.

| Gangguan | Bergeser ke | Kc berubah? |
| tambah pereaksi | hasil | tidak |
| tekanan naik (volume turun) | mol gas lebih sedikit | tidak |
| suhu naik | endoterm | **ya** |
| katalis | tidak bergeser | tidak |

Kolom terakhir adalah soal favorit. **Hanya suhu** yang mengubah K.

Kalau mol gas kiri = kanan, tekanan tidak berpengaruh. Menambah gas mulia pada volume tetap juga tidak.

## Haber–Bosch: berkompromi
N₂ + 3H₂ ⇌ 2NH₃, ΔH = −92 kJ. Suhu rendah memberi hasil banyak, tetapi terlalu lambat. Suhu tinggi cepat, tetapi hasilnya sedikit. Pabrik pupuk (di Palembang, Bontang, Gresik) memilih sekitar 450 °C, 200 atm, dengan katalis besi, dan **mengambil amonia terus-menerus**. Kira-kira setengah nitrogen dalam tubuhmu pernah melewati proses seperti ini.

## Di dalam darahmu
Hb + O₂ ⇌ HbO₂. Di paru-paru oksigen banyak → ke kanan. Di otot sedikit → ke kiri, oksigen dilepas. Di pegunungan tubuh menambah hemoglobin untuk menggeser kembali. CO terikat 200 kali lebih kuat, dan itulah bahayanya.

Kerang membuat cangkang, dan soda berbuih saat dibuka, dengan alasan yang sama.

## Dua cairan, satu sedotan
Dua gelas ukur: A berisi 50 mL air berwarna, B kosong. Pindahkan serentak dengan dua sedotan (A lebar, B sempit) sampai volumenya tidak berubah lagi. Gambar grafiknya. Tambahkan 20 mL ke A dan lanjutkan. Mana yang menirukan k maju, k balik, K, dan Le Chatelier?
