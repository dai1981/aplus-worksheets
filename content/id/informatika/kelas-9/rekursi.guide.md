## Cermin yang saling berhadapan
Berdirilah di antara dua cermin. Kamu melihat dirimu, dan di dalamnya dirimu yang lebih kecil, dan seterusnya. Rekursi mirip dengan itu, tetapi dengan satu perbedaan penting: di suatu tempat harus **berhenti**.

## Dua pertanyaan untuk menulis rekursi
1. Masalah terkecil apa yang jawabannya langsung kuketahui? → **kasus dasar**
2. Kalau masalah yang sedikit lebih kecil sudah selesai, apa sisa pekerjaanku? → **langkah rekursif**

::: Menghitung anak tangga
? Tangga punya n anak tangga. Tulis banyak langkah untuk menaikinya secara rekursif.
Kasus dasar: 0 anak tangga perlu 0 langkah.
Selain itu: naik satu, lalu naiki tangga yang tersisa n − 1.
= langkah(n) adalah 1 ditambah langkah(n − 1)
:::

## Melihat tumpukannya
!pic id_panggil

Setiap panggilan yang belum selesai menunggu di atas stack. Jawabannya baru mengalir setelah kasus dasar tercapai. Karena itu rekursi punya dua babak: **turun** (memanggil) dan **naik** (menjawab).

```py
def tampil(n):
    if n == 0:
        print("dasar")
        return
    print("turun", n)
    tampil(n - 1)
    print("naik", n)

tampil(2)
---
turun 2
turun 1
dasar
naik 1
naik 2
```

Baris **sebelum** panggilan rekursif berjalan saat turun, baris **sesudahnya** saat naik.

## Tiga contoh pendek
```py
def pangkat(a, n):
    if n == 0:
        return 1
    return a * pangkat(a, n - 1)

def jumlah_angka(n):
    if n < 10:
        return n
    return n % 10 + jumlah_angka(n // 10)

def balik(kata):
    if kata == "":
        return ""
    return balik(kata[1:]) + kata[0]

print(pangkat(2, 5), jumlah_angka(2027), balik("rasa"))
---
32 11 asar
```

Di setiap fungsi, tunjukkan: mana kasus dasarnya? Apa yang mengecil?

## Rekursi yang boros
Fibonacci f(5) memanggil f(4) dan f(3). Tetapi f(4) juga memanggil f(3) lagi.

!tree f5(f4(f3,f2),f3(f2,f1)) | f(3) dihitung dua kali, f(2) lebih sering lagi.

Untuk f(30) diperlukan lebih dari sejuta panggilan. Obatnya: **catat** jawaban yang sudah pernah dihitung.

```py
catatan = {0: 0, 1: 1}
def fib(n):
    if n not in catatan:
        catatan[n] = fib(n - 1) + fib(n - 2)
    return catatan[n]

print(fib(30))
---
832040
```

## Menara Hanoi
Pindahkan n cakram ke tiang lain, satu per satu, tanpa menaruh yang besar di atas yang kecil. Pikirkan begini: pindahkan n − 1 cakram ke tiang bantu, pindahkan yang terbesar, lalu pindahkan n − 1 cakram ke atasnya.

Banyak langkahnya 1, 3, 7, 15, 31… Setiap kali dua kali lipat ditambah satu.

## Rekursi atau perulangan?
Kalau masalahnya berupa deretan lurus, perulangan biasanya lebih hemat memori. Kalau masalahnya **bercabang**, misalnya menelusuri folder di dalam folder, rekursi jauh lebih mudah ditulis.

## Cerita tanpa akhir
Cari lagu, pantun, atau gambar yang memuat dirinya sendiri. Lalu tulis cerita empat kalimat yang rekursif, lengkap dengan kasus dasarnya, misalnya nenek yang bercerita tentang nenek yang bercerita… sampai seseorang tertidur.
