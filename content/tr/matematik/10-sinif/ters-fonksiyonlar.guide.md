## Şifreyi geri çözmek
Şifreleme: “3 ile çarp, 5 ekle.” 7 → 26. Çözme: “5 çıkar, 3’e böl.” 26 → 7. Hem **işlemler** ters hem **sıra** ters. Çorabı sonra ayakkabıyı giyersin, çıkarırken önce ayakkabı.

f(x) = 3x + 5 → f⁻¹(x) = {x − 5//3}

f⁻¹(x) ile {1//f(x)} aynı şey **değil**. Buradaki −1 bir kuvvet değil, “geri” işareti.

## Tablodan okumak
| x | 1 | 2 | 3 | 4 |
| f(x) | 6 | 1 | 4 | 9 |

f⁻¹(4) = 3 (çıktısı 4 olan girdi). f(4) = 9. f⁻¹(f(2)) = 2: gidip dönmek.

## Her fonksiyonun geri vitesi yok
f(x) = x²: 9 nereden geldi, 3’ten mi −3’ten mi? Geri dönüş belirsiz. Ters için **bire bir ve örten** olmalı. [0, ∞)’a daraltınca tek cevap: f⁻¹(x) = √x. Karekökün yalnız pozitif olmasının asıl nedeni bu daraltma.

!fn -1 6 -1 6 1 1 x^2@0:2.4 sqrt(x)@0:6 ~x 2,4 4,2 | x², √x ve ayna y = x

(2, 4) ile (4, 2): koordinatlar yer değiştirdi. Bütün grafik y = x’e göre yansıdı. Tanım kümesi ile görüntü kümesi de yer değiştirir.

## Dört aile, dört ters
| f | f⁻¹ |
| ax + b | {x − b//a} |
| (x − 1)² + 3, x ≥ 1 | √(x − 3) + 1, x ≥ 3 |
| √(x − 2) | x² + 2, **x ≥ 0** |
| {1/x} | {1/x} |

Üçüncü satırdaki x ≥ 0 yazılmazsa ters fonksiyon, parabolün fazladan yarısını da almış olur.

::: Rasyonel
? f(x) = {2x + 1//x − 3}
y(x − 3) = 2x + 1
xy − 2x = 3y + 1
x(y − 2) = 3y + 1
= f⁻¹(x) = {3x + 1//x − 2}
:::

f’nin asimptotları x = 3, y = 2; tersininki x = 2, y = 3. Beklediğin gibi.

## Kendi kendinin tersi
f(x) = 10 − x: f(3) = 7, f(7) = 3. Grafiği y = x’e göre zaten simetrik. {1/x} de öyle. Aynaya bakıp kendini gören fonksiyonlar.

## Anlamını oku
f(t), t dakikada dolan litre ise f⁻¹(90), “90 litre **kaçıncı dakikada**?” demektir. Birimler de yer değiştirdi. Celsius → Fahrenheit f ise f⁻¹(86) = 30.

## Çift yönlü makine
Üç işlemli bir şifre uydur (biri kare alma olsun, girdi pozitif). Mesajındaki harfleri 1–29’a çevirip şifrele. Arkadaşına yalnız ileri kuralı ver; tersini kendi bulup çözsün. Kare almayı negatif girdilere de açsaydınız hangi harfler karışırdı?
