## Oynak çerçeve
Dört çıtayı uçlarından çivile. Sallanır! Kenarlar aynı kaldığı hâlde açılar değişir. Üçgende bu olmazdı (KKK). Bir çapraz çıta ekle: iki üçgen oldu, kilitlendi. Kapı iskeletlerindeki çapraz tahta bundan.

Demek dörtgeni belirlemek için dört kenar **yetmez**; beş bilgi gerekir.

## 360 nereden?
Bir köşegen iki üçgen yapar: 2 × 180° = 360°. İçbükey dörtgende köşegeni **içerideki** köşeden çizmelisin; dıştan geçen köşegenle ispat bozulur.

::: Oranlı açılar
? İç açılar 2 : 3 : 3 : 4
12 pay, bir pay 30°
= 60°, 90°, 90°, 120°
:::

## İki açıortayın açısı
!geo A=0,0 B=6,0 C=5,3.5 D=1.5,4 E=3,1.7 AB BC CD DA ~AE ~BE | A ile B’nin açıortayları E’de

AEB = 180° − {A + B//2} = {C + D//2}. Çünkü A + B = 360° − (C + D). C = 110°, D = 100° → AEB = 105°. A ile B’yi ayrı ayrı bilmeye gerek kalmadı.

## Kenar ortalarının sürprizi
Herhangi bir dörtgenin kenar ortalarını birleştir. **Her zaman paralelkenar** çıkar (Varignon). Neden? [AC] köşegenini çiz: karşılıklı iki yeni kenar, ABC ve ADC üçgenlerinin orta tabanı. İkisi de [AC]’ye paralel ve yarısı.

!geo A=0,0 B=6,0 C=7,4 D=1.5,3 P=3,0 Q=6.5,2 R=4.25,3.5 S=0.75,1.5 [PQRS] AB BC CD DA PQ QR RS SP ~AC | Yeşil: kenar ortaları

- Çevresi: |AC| + |BD|
- Alanı: ABCD’nin yarısı

## Köşegenlerle alan
Alan = {1/2} × |AC| × |BD| × sin θ (θ köşegenler arası açı). Dik kesişirse sin 90° = 1: yarı çarpım. Eşkenar dörtgen, deltoid ve kare bu özel hâlin üyeleri; dik kesişen **her** dörtgende geçerli.

::: Alan
? Köşegenler 12 ve 10, aralarında 30°
{1/2} × 120 × {1/2}
= 30
:::

Köşegenler dik kesişiyorsa a² + c² = b² + d². Dört Pisagor yazıp topla; bir satırda çıkar.

## Alan parçaları
Köşegenler dörtgeni dört üçgene böler: S₁, S₂, S₃, S₄ (sırayla). S₁ × S₃ = S₂ × S₄. Yükseklikleri ortak olduğundan oranlar eşit. 6, 9, 12 → dördüncüsü 6 × 12 ÷ 9 = 8.

## Kenar sınırı
Bir kenar, öteki üçünün toplamından kısa olmalı. 3, 4, 5, 13: 12 < 13, olmaz.

## Varsayım laboratuvarı
Dinamik geometri programında rastgele bir dörtgen çiz, kenar ortalarını birleştir. Dıştaki köşeleri sürükleyerek içtekinin dikdörtgen, eşkenar dörtgen ve kare olduğu anları yakala. Her biri için **köşegenlere** bakıp bir varsayım yaz, sonra orta tabanla ispatla. Dıştaki dörtgenin özel olması gerekiyor mu?
