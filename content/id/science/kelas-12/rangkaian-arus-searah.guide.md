## Senter yang redup sebelum mati
Voltmeter pada baterai tua menunjukkan 1,4 V, hampir seperti baru. Pasang di senter: redup. Bagaimana mungkin? Yang rusak bukan GGL-nya, melainkan **hambatan dalamnya** yang membesar. Tegangan baru “hilang” saat arus mengalir.

## Tegangan jepit dari grafik
!fn 0 6 0 14 1 2 12-1*x 12-2*x@0:6 .A,4,8 .B,4,4 | Tegangan jepit (V) terhadap arus (A). Keduanya ber-GGL 12 V, hambatan dalamnya 1 Ω dan 2 Ω.

Perpotongan dengan sumbu tegak = GGL. Kemiringan = −r.

::: Menyalakan motor
? Aki 12 V, r = 0,02 Ω. Starter menarik 100 A. Berapa tegangan jepitnya? Mengapa lampu depan meredup?
Penurunan: 100 × 0,02 = 2 V.
12 − 2 = 10.
= 10 V, lampu mendapat tegangan lebih kecil
:::

## Kirchhoff: dua hukum kekekalan
- **Titik cabang**: muatan kekal. Yang masuk = yang keluar.
- **Loop**: energi kekal. Naik gunung lalu kembali ke titik awal, beda tinggi totalnya nol.

Langkah untuk loop:

1. Tebak arah arus. Salah pun tidak apa-apa.
2. Pilih arah berjalan.
3. Lewat hambatan searah arus: −IR. Melawan arus: +IR.
4. Lewat sumber dari − ke +: +ε. Dari + ke −: −ε.
5. Jumlahnya nol.

::: Dua sumber berhadapan
? Satu loop: ε₁ = 18 V, ε₂ = 6 V berlawanan arah, R total 4 Ω (termasuk hambatan dalam). Berapa arusnya?
18 − 6 − 4I = 0.
I = 3 A, searah ε₁.
Artinya sumber 6 V sedang **diisi**.
= 3 A
:::

Hasil negatif berarti arahnya kebalikan dari tebakanmu. Jangan mengulang dari awal.

## Jembatan Wheatstone
Bila R₁ × R₃ = R₂ × R₄ (yang berhadapan), hambatan di tengah tidak dialiri arus dan boleh dicabut dari gambar. Timbangan digital memakainya: beban meregangkan kawat halus dan mengganggu keseimbangan jembatan.

## Hambatan dari bentuknya
R = ρL : A.

::: Kawat ditarik
? Kawat 10 Ω ditarik sampai panjangnya dua kali. Volumenya tetap. Berapa hambatannya?
Panjang 2 kali, luas penampang menjadi ½.
10 × 2 × 2 = 40.
= 40 Ω, bukan 20 Ω
:::

Hambatan logam **naik** saat panas, semikonduktor **turun**. Lampu pijar paling sering putus tepat saat dinyalakan: filamen dingin → arus besar.

## Tiga wajah daya
P = VI = I²R = V² : R. Mana yang dipakai? Lihat yang **sama**.

- Seri: I sama → P = I²R → hambatan besar paling terang.
- Paralel: V sama → P = V² : R → hambatan **kecil** paling terang.

Dua lampu 220 V, 25 W dan 100 W, dipasang seri: yang 25 W lebih terang!

Alat 220 V 440 W dipasang pada 110 V: dayanya {1/4}, yaitu 110 W, bukan 220 W.

## Keselamatan
Kulit kering puluhan kilo-ohm, kulit basah bisa di bawah seribu ohm. Pada 220 V arus lewat tubuh basah bisa mencapai ratusan miliampere; 30 mA saja sudah berbahaya. ELCB (GFCI) memutus pada selisih 30 mA antara kabel pergi dan pulang. MCB melindungi kabel, ELCB melindungi **manusia**.

## Membongkar kesalahpahaman
“Elektron melaju secepat cahaya di kabel.” Hanyutannya kurang dari 1 mm/s. Yang cepat adalah **medannya**, seperti dorongan pada barisan orang.

“Baterai adalah sumber arus tetap.” Arusnya ditentukan rangkaian.

## Membedah baterai bekas
Ukur V baterai tanpa beban, lalu dengan hambatan 10 Ω, 5 Ω, 2 Ω (sebentar saja). Gambar V terhadap I untuk baterai baru, setengah pakai, dan “mati”. Tentukan GGL dan r masing-masing. Setelah itu buang di kotak sampah elektronik, bukan di tempat sampah biasa.
