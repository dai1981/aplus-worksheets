## Kukla, sahne, senaryo

Blok tabanlı ortam küçük bir tiyatrodur. **Kukla** oyuncu, **sahne** dekor, bloklar da senaryodur. Perdeyi bir olay açar: yeşil bayrağa tıklamak, bir tuşa basmak, kuklaya dokunmak. Olay bloğu olmayan bloklar sahnede durur ama oynamaz.

```blocks
yeşil bayrağa tıklanınca
10 adım git
"Merhaba İzmir!" söyle
| En kısa oyun: bir olay, iki eylem
```

## Uzun yazma, tekrarla

Kare çizmek için “100 adım git, 90 derece dön” ikilisini dört kez alt alta koyabilirsin. Sekiz blok eder. Döngüyle üç blok yeter.

```blocks
yeşil bayrağa tıklanınca
4 kez tekrarla
  100 adım git
  90 derece dön
```

::: Beşgen istiyorum
? Kaç kez tekrar, kaç derece?
Beş kenar var: 5 tekrar.
Kukla tam bir tur döner: 360 ÷ 5 = 72
= 5 kez tekrarla: git, 72 derece dön.
:::

!graph 30 120 üçgen:120 kare:90 beşgen:72 altıgen:60 | Kenar arttıkça dönüş küçülür

## Kutunun adı: değişken

Puan, can, süre… Oyunda değişen her sayı bir **değişkende** durur. İki blok birbirine çok karışır:

| Blok | Puan 8 iken |
| puan = 5 yap | 5 olur, eski değer silinir |
| puanı 5 değiştir | 13 olur, üstüne eklenir |

## Döngü içinde mi, dışında mı?

```blocks
yeşil bayrağa tıklanınca
puan = 0 yap
3 kez tekrarla
  puanı 4 değiştir
puanı 1 değiştir
```

::: Elle izle
? Program bitince puan kaç?
Başta 0. Döngüde: 4, 8, 12.
Döngüden sonra bir kez daha: 12 + 1
= 13. Son blok içeride olsaydı 3 × 5 = 15 olurdu.
:::

## Karar veren blok

```blocks
yeşil bayrağa tıklanınca
sürekli tekrarla
  eğer kenara değiyor mu? ise
    sektir
  değilse
    5 adım git
```

“Eğer” tek başına yalnız **o an** bakar. Oyun boyunca denetlesin istiyorsan onu “sürekli tekrarla” içine koy.

## Sık görülen dört arıza

- Kukla baş aşağı döndü: Dönüş biçimini “sağ-sol” yap.
- Puan 40’tan başladı: Başta sıfırlamayı unuttun.
- Hiçbir şey olmadı: Olay bloğu eksik ya da bloklar birbirine değmiyor.
- Kukla bir anda kayboldu: Adım sayısı çok büyük; araya “0,1 saniye bekle” koy.

## İki komutlu mini oyun

Ok tuşlarıyla yürüyen bir martı ve denize düşen simitler tasarla. Martı simide değince puan 1 artsın, puan 10 olunca “Doydum!” desin. Önce kâğıda üç cümleyle yaz: Ne başlatır, ne tekrarlanır, neye karar verilir? Sonra blokları diz.
