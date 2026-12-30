## Längs grenarna och mellan dem
!tree Påse(röd(röd,blå),blå(röd,blå)) | Två dragningar. Skriv sannolikheten på varje gren.

Påsen har 4 röda och 6 blå. Du lägger **inte** tillbaka.
|Väg|Uträkning|Värde|
|röd, röd|{4/10} · {3/9}|{12/90}|
|röd, blå|{4/10} · {6/9}|{24/90}|
|blå, röd|{6/10} · {4/9}|{24/90}|
|blå, blå|{6/10} · {5/9}|{30/90}|

Längs en väg: multiplicera. Olika färg är två vägar: {48/90} = {8/15}.
## Med återläggning
Lägger du tillbaka är nämnaren 10 båda gångerna. P(två röda) = 0,4 · 0,4 = 0,16. Utan återläggning var det ungefär 0,13. Skillnaden är liten i en stor påse och stor i en liten.
## Beroende eller oberoende?
Slantar och tärningar är oberoende. Kort ur en lek utan att lägga tillbaka är beroende. Väder två dagar i rad är beroende, för regn kommer ofta i perioder. Att multiplicera fungerar rakt av bara om du använder rätt sannolikhet i steg två.
## Minst en gång
::: Fem frågor
? Du gissar på fem frågor med fyra alternativ. Hur stor är chansen att få minst ett rätt?
Alla fel: 0,75⁵ ≈ 0,237
1 − 0,237
≈ 76 %
:::
## Väntevärde i spel
En lott för 25 kr har chansen 1 på 200 att ge 2 000 kr och 1 på 20 att ge 50 kr. I snitt får du tillbaka 10 + 2,50 = 12,50 kr. Halva insatsen. Så är spel byggda: enskilda vinner, men i längden vinner den som säljer.
## Test som har fel ibland
Ett larm piper i 99 % av inbrotten, men också felaktigt 1 gång på 100 nätter. Inbrott är sällsynt, kanske en natt på tusen. Då är de flesta larm falska! Räkna på 100 000 nätter och se.
## Simulera
```
import random
minst = 0
for i in range(10000):
    ratt = 0
    for f in range(5):
        if random.random() < 0.25:
            ratt += 1
    if ratt >= 1:
        minst += 1
print(minst / 10000)
```
Jämför med svaret ovan. Ändra till ”minst två rätt” och gissa först.
