## Jarum yang tidak mau diam
Pada tahun 1820 Hans Christian Oersted sedang mengajar. Ia menyalakan arus di seutas kawat, dan jarum kompas di sebelahnya bergerak. Tidak ada magnet di dekat situ. Dalam satu sore dua ilmu yang terpisah, listrik dan magnet, menjadi satu.

## Magnet di dalam magnet
Besi terdiri dari jutaan daerah kecil yang disebut **domain**. Pada paku biasa arahnya acak dan saling menghapus. Digosok dengan magnet, arahnya menjadi sama. Dipukul atau dipanaskan, kembali kacau.

!draw 340 160 ; r 100 64 70 32 R ; r 170 64 70 32 B ; t 135 87 "U" 20 W ; t 205 87 "S" 20 W ; c S 3 "M104 60C40 -10 300 -10 236 60" ; c S 3 "M118 60C90 24 250 24 222 60" ; c S 3 "M104 100C40 170 300 170 236 100" ; c S 3 "M118 100C90 136 250 136 222 100" ; > 160,33 182,33 K ; > 160,127 182,127 K ; > 98,80 50,80 K ; > 290,80 244,80 K | Garis gaya keluar dari kutub utara dan masuk ke kutub selatan.

Kalau magnet dipotong, tidak didapat kutub utara sendirian. Selalu lahir dua magnet lengkap.

## Kompas menunjuk apa?
Kutub utara jarum kompas tertarik ke arah utara. Kutub yang berlawananlah yang tarik-menarik. Jadi di dekat Kutub Utara Bumi terdapat kutub **selatan** magnet Bumi. Selain itu kompas tidak menunjuk tepat ke utara geografis. Selisihnya, **deklinasi**, di Indonesia hanya beberapa derajat, dan berubah perlahan.

## Menguatkan elektromagnet
!pic id-elektromagnet | Paku, kawat berlapis email, dan baterai.

::: Rancang percobaannya
? Raka menguji pengaruh jumlah lilitan: 20 lilitan dengan 1 baterai mengangkat 4 klip, 40 lilitan dengan 2 baterai mengangkat 15 klip. Apa yang keliru?
Ia mengubah jumlah lilitan **dan** arusnya.
Tidak diketahui mana yang berpengaruh.
= baterainya harus dibuat sama
:::

Elektromagnet bisa dimatikan. Itulah kelebihannya: derek besi tua, bel listrik, kunci pintu hotel, dan kereta maglev.

## Gaya pada kawat: dari listrik ke gerak
Kawat berarus di dalam medan magnet terdorong. F = B × I × L. Lilitkan kawatnya menjadi kumparan dan dorongannya memutar: jadilah motor untuk kipas, blender, dan motor listrik.

## Kebalikannya: Faraday
!draw 340 140 ; r 30 50 90 34 R 3 ; r 75 50 45 34 B 3 ; t 52 73 "U" 18 W ; t 98 73 "S" 18 W ; > 40,36 110,36 K ; c O 5 "M200 40v54M214 40v54M228 40v54M242 40v54M256 40v54" ; o 310 67 18 W ; t 310 73 "G" 16 K ; - 200,94 200,120 N 3 ; - 200,120 310,120 N 3 ; - 310,120 310,86 N 3 ; - 256,40 256,24 N 3 ; - 256,24 310,24 N 3 ; - 310,24 310,48 N 3 | Magnet digerakkan masuk ke kumparan, jarum galvanometer menyimpang.

Kata kuncinya **perubahan**. Magnet kuat yang diam di dalam kumparan tidak menghasilkan apa-apa. Supaya tegangannya besar: gerakkan lebih cepat, tambah lilitan, pakai magnet lebih kuat.

Dinamo sepeda, PLTA, dan kincir angin semuanya memakai hal yang sama.

## Transformator
Np : Ns = Vp : Vs. Lilitan sekunder lebih banyak → tegangan naik.

::: Pengisi daya
? Trafo 1.100 lilitan primer pada 220 V harus menghasilkan 5 V. Berapa lilitan sekundernya?
220 : 5 = 44 kali lebih kecil.
1.100 : 44 = 25.
= 25 lilitan
:::

PLN menaikkan tegangan sampai ratusan ribu volt untuk pengiriman jarak jauh. Dengan daya yang sama arusnya menjadi kecil, dan panas yang terbuang di kabel berkurang. Trafo hanya bekerja dengan **arus bolak-balik**, sebab arus searah tidak menghasilkan perubahan.

## Dua kesalahan yang mahal
“Semua logam ditarik magnet.” Hanya besi, nikel, kobalt, dan campurannya. Aluminium, tembaga, emas, tidak.

“Trafo step-up menghasilkan energi lebih banyak.” Tegangan naik, arus turun. Dayanya tetap (dikurangi sedikit kehilangan).

## Senter kocok
Isi pipa plastik dengan magnet neodimium. Lilitkan 500 putaran kawat email di tengahnya, sambungkan ke LED. Kocok. LED berkedip! Catat: berapa kedipan setiap kocokan, dan mengapa dua? (Jauhkan magnet kuat dari anak kecil: berbahaya bila tertelan.)
