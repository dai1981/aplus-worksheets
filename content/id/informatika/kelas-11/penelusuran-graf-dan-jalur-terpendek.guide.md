## Dua cara tersesat di labirin
Cara pertama: pilih satu lorong dan masuk terus sampai buntu, baru mundur ke persimpangan terakhir. Itu **DFS**. Cara kedua: kirim teman-teman ke semua lorong sekaligus, satu langkah setiap kali. Itu **BFS**. Yang kedua pasti menemukan jalan keluar dengan langkah paling sedikit.

!net A=40,80 B=120,30 C=120,130 D=210,30 E=210,130 F=290,80 A-B A-C B-D C-E D-E D-F 330x160 | Pilih tetangga menurut abjad.

- BFS dari A: A B C D E F
- DFS dari A: A B D E C F

Pada DFS, dari D kita ke E (bukan F), lalu dari E ke C. Setelah C buntu, kita mundur ke E, lalu ke D, dan barulah F.

## Kodenya hampir kembar
```py
from collections import deque
g = {"A": "BC", "B": "AD", "C": "AE", "D": "BEF", "E": "CD", "F": "D"}

def bfs(awal):
    antre, sudah = deque([awal]), [awal]
    while antre:
        s = antre.popleft()
        for t in g[s]:
            if t not in sudah:
                sudah.append(t)
                antre.append(t)
    return "".join(sudah)

def dfs(s, sudah):
    sudah.append(s)
    for t in g[s]:
        if t not in sudah:
            dfs(t, sudah)
    return "".join(sudah)

print(bfs("A"), dfs("A", []))
---
ABCDEF ABDECF
```

## Kalau setiap jalan punya panjang
Sisi paling sedikit belum tentu paling cepat. Lewat tol yang memutar bisa lebih singkat daripada satu jalan yang macet. Graf seperti ini disebut **berbobot**, dan BFS biasa tidak cukup.

## Dijkstra dengan tabel
!net P=40,80 Q=130,30 R=130,130 S=230,30 T=300,100 P-Q:4 P-R:1 R-Q:2 Q-S:5 R-S:8 S-T:3 330x160 | Bobot dalam menit. Mulai dari P.

Tulis jarak sementara. Setiap putaran, pilih simpul yang **belum pasti** dengan jarak terkecil, tandai pasti, lalu perbaiki tetangganya.

| Dipastikan | Q | R | S | T |
| P (0) | 4 | 1 | – | – |
| R (1) | 3 | pasti | 9 | – |
| Q (3) | pasti | pasti | 8 | – |
| S (8) | pasti | pasti | pasti | 11 |

Jarak ke Q turun dari 4 menjadi 3, karena lewat R hanya 1 + 2. Jarak ke S turun dari 9 menjadi 8.

::: Membaca rutenya
? Bagaimana rute tercepat dari P ke T?
Mundur dari T: jarak 11 datang dari S (8 + 3).
S datang dari Q (3 + 5). Q datang dari R (1 + 2). R datang dari P.
= P, R, Q, S, T dengan waktu 11 menit
:::

Karena itu, selain jarak, catat juga **dari mana** jarak itu datang.

## Mengapa boleh dipastikan?
Simpul dengan jarak sementara terkecil tidak mungkin diperbaiki lagi. Jalan lain ke sana harus melewati simpul yang sudah lebih jauh, lalu ditambah bobot positif. Alasan ini runtuh kalau ada bobot **negatif**. Untuk itu diperlukan algoritma lain.

## Memilih alat
| Pertanyaan | Alat |
| Adakah jalannya? | BFS atau DFS |
| Langkah paling sedikit? | BFS |
| Waktu atau ongkos paling kecil? | Dijkstra |
| Adakah siklus? | DFS |

Aplikasi peta memakai gagasan Dijkstra dengan tambahan: arah ke tujuan didahulukan supaya tidak menelusuri jalan ke arah yang berlawanan. Namanya A*.

## Rute terbaik ke sekolah
Gambar graf dari rumahmu ke sekolah dengan paling sedikit enam simpul (persimpangan, jembatan, pasar). Beri bobot menit menurut pengalamanmu pada pukul 06.30. Jalankan Dijkstra dengan tabel. Lalu ubah satu bobot, misalnya karena hari pasar. Apakah rute terbaikmu berubah?
