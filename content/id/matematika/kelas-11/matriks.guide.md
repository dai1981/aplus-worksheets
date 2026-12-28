## Tabel yang bisa dihitung
Penjualan dua warung dalam dua hari:

| | Kopi | Teh |
| Warung A | 20 | 15 |
| Warung B | 12 | 30 |

Harga kopi 5 (ribuan), teh 4. Pendapatan A: 20 × 5 + 15 × 4 = 160. Pendapatan B: 12 × 5 + 30 × 4 = 180. Perhitungan “baris kali kolom” ini persis **perkalian matriks**:

[[20 15; 12 30]] × [[5; 4]] = [[160; 180]]

## Kapan bisa dikalikan?
(m × **n**) dan (**n** × p): bilangan di tengah harus sama, hasilnya m × p. Matriks 2 × 3 kali 3 × 1 menghasilkan 2 × 1. Dibalik, perkalian itu tidak ada.

Bahkan kalau keduanya ada, AB dan BA biasanya berbeda. Jangan menukar urutan.

::: Baris kali kolom
? [[1 2; 3 4]] × [[2 0; 1 1]]
Baris 1: 1 × 2 + 2 × 1, yaitu 4; 1 × 0 + 2 × 1, yaitu 2
Baris 2: 3 × 2 + 4 × 1, yaitu 10; 3 × 0 + 4 × 1, yaitu 4
= [[4 2; 10 4]]
:::

## Determinan sebagai luas
Dua kolom matriks adalah dua vektor. Nilai |ad − bc| adalah luas **jajargenjang** yang dibentuknya. Kalau determinannya nol, kedua vektor segaris: luasnya hilang, dan matriksnya tidak punya invers.

## Invers
A⁻¹ = {1//ad − bc} × [[d −b; −c a]]. Tukar a dan d, ubah tanda b dan c. Periksa selalu: A × A⁻¹ harus menjadi [[1 0; 0 1]].

A = [[3 2; 1 4]] berdeterminan 10, jadi A⁻¹ = [[0,4 −0,2; −0,1 0,3]].

## Menyelesaikan sistem persamaan
3x + 2y = 16 dan x + 4y = 12 ditulis AX = B. Kalikan **dari kiri** dengan A⁻¹: X = A⁻¹B.

x = 0,4 × 16 − 0,2 × 12 = 4, y = −1,6 + 3,6 = 2.

Untuk XA = B, inversnya di sebelah kanan: X = BA⁻¹.

## Matriks memindahkan titik
| Matriks | Pengaruhnya |
| [[1 0; 0 −1]] | cermin sumbu x |
| [[0 −1; 1 0]] | putar 90° berlawanan jarum jam |
| [[2 0; 0 2]] | perbesar dua kali |

Kolom pertama menunjukkan ke mana (1, 0) pergi, kolom kedua ke mana (0, 1) pergi. Dengan itu kamu bisa menyusun matriks sendiri.

## Transpos
Baris menjadi kolom. (AB)ᵀ = BᵀAᵀ, urutannya terbalik, begitu juga (AB)⁻¹ = B⁻¹A⁻¹.

## Sandi matriks
Ubah pesan menjadi pasangan bilangan dan kalikan dengan matriks kunci berdeterminan 1, misalnya [[2 1; 1 1]]. Kirimkan. Penerima memakai inversnya. Mengapa determinan 1 nyaman dipakai? Apa yang terjadi kalau kuncinya [[2 4; 1 2]]?
