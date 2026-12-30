## Längd och riktning
Punkten a + bi kan också beskrivas med avståndet r till origo och vinkeln v från den positiva reella axeln, **argumentet**. a = r cos v, b = r sin v, alltså z = r(cos v + i sin v).

!draw 230 160 ; - 15,130 220,130 K 1 ; - 40,150 40,10 K 1 ; > 40,130 160,40 G ; ~ 160,40 160,130 O ; t 90 78 "r" 15 G ; t 72 122 "v" 14 B ; t 100 147 "a = r cos v" 13 K ; t 192 88 "r sin v" 13 O ; t 172 34 "z" 15 G | Samma punkt, två beskrivningar.
## Argumentet kräver en skiss
z = −1 + √3 i: r = 2 och tan v = −√3. Räknaren säger −60°, men punkten ligger i **andra** kvadranten. Rätt är 120°. Arctan ser bara kvoten, inte tecknen var för sig.
|z|r|arg z|
|1 + i|√2|45°|
|−3|3|180°|
|−2i|2|270° eller −90°|
## Multiplikation är vridning
Multiplicera längderna, addera argumenten. Bevis: (cos u + i sin u)(cos v + i sin v) har realdelen cos u cos v − sin u sin v, som är cos(u + v), och imaginärdelen sin(u + v). Additionsformlerna är alltså samma sak som multiplikation av komplexa tal!

Att gånga med i är att vrida 90°.
## De Moivres formel
zⁿ = rⁿ(cos nv + i sin nv).
::: En hög potens
? Beräkna (1 + i)¹⁰.
r¹⁰ = (√2)¹⁰ = 32
10 · 45° = 450°, samma som 90°
= 32i
:::
Med parenteser hade det krävt nio multiplikationer.
## Rötter fördelar sig jämnt
z³ = 8 har tre lösningar. r = 2 och 3v = 0° + n · 360° ger v = 0°, 120° och 240°. De bildar en liksidig triangel. z⁵ = 1 ger en regelbunden femhörning. Glömmer du n · 360° hittar du bara ett hörn.
## Exponentialform
e^(iv) = cos v + i sin v är Eulers formel, med v i **radianer**. Då är produktregeln bara en potenslag: e^(iu) · e^(iv) = e^(i(u + v)). Sätt v = π, så får du e^(iπ) + 1 = 0.
## Vrid en triangel
Välj tre hörn som komplexa tal. Multiplicera alla med cos 30° + i sin 30°. Rita före och efter. Hur ska du göra om vridningen ska ske runt punkten 2 + i i stället för origo?
