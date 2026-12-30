## P som i probability
P(röd) läses ”sannolikheten för röd”. Med 3 röda av 10 kulor är P(röd) = {3/10} = 0,3 = 30 %. Alla sannolikheter i ett försök har summan 1.
## Komplementet sparar tid
P(inte sexa) = 1 − {1/6} = {5/6}. Hittar du ordet ”minst” i en uppgift är komplementet nästan alltid rätt väg.
## Träddiagram: multiplicera längs, addera mellan
!tree Start(vinst(vinst,nit),nit(vinst,nit)) | Två lotter. Varje gren har en sannolikhet.

Anta att vinst är 0,2 och nit 0,8, varje gång.
|Väg|Räkna|Sannolikhet|
|vinst, vinst|0,2 · 0,2|0,04|
|vinst, nit|0,2 · 0,8|0,16|
|nit, vinst|0,8 · 0,2|0,16|
|nit, nit|0,8 · 0,8|0,64|

Exakt en vinst: 0,16 + 0,16 = 0,32. Minst en vinst: 1 − 0,64 = 0,36. Kontrollera att alla fyra blir 1.
## Utan att lägga tillbaka
5 kulor, 2 är gula. Dra två. P(två gula) = {2/5} · {1/4} = {2/20} = {1/10}. Både täljare och nämnare minskar, för en gul kula ligger redan i handen.
## Relativ frekvens
En häftstift kastas 200 gånger och landar med spetsen upp 124 gånger. 124 : 200 = 0,62. Ingen formel kan ge det värdet i förväg. Efter fler kast blir uppskattningen säkrare.
::: Vad är rättvist?
? Du vinner om summan av två tärningar är 10 eller mer. Hur stor är chansen?
10 på 3 sätt, 11 på 2 och 12 på 1
{6/36}
= {1/6}
:::
## Oberoende händelser
Tärningen har inget minne. Efter fem sexor i rad är chansen för en till fortfarande {1/6}. Däremot är chansen för **sex i rad**, räknat innan du börjat, mycket liten: ungefär en på 47 000.
## Simulera i Python
```
import random
traffar = 0
for i in range(10000):
    if random.randint(1, 6) + random.randint(1, 6) >= 10:
        traffar += 1
print(traffar / 10000)
```
Vilket värde väntar du dig, ungefär? Kör tre gånger. Ändra gränsen till 7 och räkna ut det teoretiska värdet först.
