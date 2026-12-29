## Kütüphane defterinden çıkan sır

Okul kütüphanesinin defterinde 320 satır var: tarih, sınıf, kitap türü, kaç günde geri geldiği. Satır satır okuyan hiçbir şey anlamaz. **Veri analizi** bu kalabalığa soru sormaktır: “En çok hangi tür okunuyor?”, “Kitaplar tatilden önce mi artıyor?”

!flow soru ; veri ; temizlik ; grafik | Yol hep sorudan başlar

## Önce temizlik

| Sınıf | Gün |
| 7-A | 12 |
| 7a | 9 |
| 7-A | on |
| 7-B | 140 |

Üç sorun var. “7a” ile “7-A” bilgisayara göre iki ayrı sınıftır. “on” sayı değildir, toplama girmez. 140 gün ise ya kayıp bir kitap ya da yazım yanlışıdır; silmeden önce deftere bakılır.

## Sıralama, filtreleme

**Sıralama** satırların yerini değiştirir, hepsi kalır. **Filtreleme** koşula uymayanları gizler, hiçbirini silmez. Sıralarken bütün tabloyu seç. Yalnız notlar sütununu sıralarsan Ali’nin notu Zeynep’in yanına geçer ve bunu sonra kimse anlamaz.

## EĞER: Tabloda karar

`=EĞER(B2>=50;"geçti";"kaldı")` üç parçadan oluşur: soru, evet cevabı, hayır cevabı. Aralarında noktalı virgül vardır.

::: Üç seçenekli karar
? 85 ve üstüne “takdir”, 70 ve üstüne “teşekkür”, ötekilere “-” yazılsın.
Hayır bölümüne ikinci bir EĞER konur.
Büyük sınır önce sorulur.
= `=EĞER(B2>=85;"takdir";EĞER(B2>=70;"teşekkür";"-"))`
:::

## Saymak ve oran bulmak

`=EĞERSAY(C2:C21;"roman")` yirmi satırdaki romanları sayar.

::: Roman payı
? 20 kitabın 9’u roman. Yüzde kaç?
9 ÷ 20 = 0,45
= %45. Hücreyi yüzde biçimine getirirsen 0,45 yerine %45 görünür.
:::

## Ortalama mı, ortanca mı?

Beş arkadaşın haftalık harçlığı: 100, 120, 120, 130, 530 TL.

- Ortalama: 1.000 ÷ 5 = 200 TL
- Ortanca (sıradaki orta değer): 120 TL

Tek bir büyük sayı ortalamayı yukarı çekti. Grubu daha iyi anlatan sayı burada ortancadır.

## Grafik yalan söyler mi?

!trend 0 20 100 A:78 B:82 | Eksen 0’dan başlıyor: fark küçük

!trend 76 2 84 A:78 B:82 | Eksen 76’dan başlıyor: aynı sayılar, dev bir fark

İki grafik de doğru, ama ikincisi göz yanıltır. Bir grafik görünce önce düşey eksenin nereden başladığına bak.

## Sınıf anketi

“Okula nasıl geliyorsun, kaç dakika sürüyor?” sorusunu yirmi kişiye sor. Ad yazma. Tabloda ortalama süreyi, en uzun süreyi ve her ulaşım türünün sayısını bul. Tek bir grafik ve altına tek cümle: “Verimiz şunu gösteriyor: …”
