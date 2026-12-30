## Parallella linjer och en transversal
!para 62 a b c d e f g h | En sned linje skär två parallella. Åtta vinklar, men bara två storlekar.

- **Likbelägna** vinklar sitter på samma plats i varje korsning. De är lika.
- **Alternatvinklar** ligger på var sin sida om transversalen, mellan linjerna. De är också lika.
- **Sidovinklar** har summan 180°.

Allt gäller bara om linjerna är parallella. Omvänt: är likbelägna vinklar lika **är** linjerna parallella.
## Vinkelsumman i en polygon
Dra diagonaler från ett enda hörn. En n-hörning delas i n − 2 trianglar.
|n|Trianglar|Summa|Vinkel om regelbunden|
|5|3|540°|108°|
|6|4|720°|120°|
|8|6|1 080°|135°|
|10|8|1 440°|144°|
## Yttervinklarna är enklare
Gå runt en månghörning. I varje hörn svänger du. Tillbaka vid starten har du snurrat ett varv: 360°. I en regelbunden n-hörning är varje sväng 360° : n. För en tiohörning är det 36°, och den inre vinkeln 180 − 36 = 144°.
::: Hur många hörn?
? En regelbunden polygon har vinklar på 156°. Hur många hörn har den?
Yttervinkeln är 24°
360 : 24
= 15 hörn
:::
## Plattsättarens problem
Runt en punkt måste vinklarna bli 360°. Kvadrater: 4 · 90. Trianglar: 6 · 60. Sexhörningar: 3 · 120. Åttahörningar går inte ensamma, men 135 + 135 + 90 = 360. Lägg en liten kvadrat i mellanrummet, som på många gamla golv.
## Räkna och motivera i flera steg
En likbent triangel har toppen på en av två parallella linjer. Kedjan kan bli: alternatvinklar → likbent → vinkelsumma. Skriv ett skäl per rad. En kedja är inte starkare än den svagaste motiveringen.
## Kod som ritar
```
import turtle
n = 7
for i in range(n):
    turtle.forward(60)
    turtle.right(360 / n)
```
Vad händer om n är 3, 12 eller 100? Vad händer om du ändrar svängen till 144 och n till 5? Det blir ingen femhörning, men något vackert.
