## Maskinen på fabriken
Stoppa in deg, få ut en bulle. Du behöver inte veta hur ugnen är byggd, bara vad som ska in och vad som kommer ut. En funktion är en sådan maskin, och det fina är att du får bygga den själv.

## Delarna har namn
!pic sed-funktion | Överst byggs funktionen, längst ner används den.

```py
def fahrenheit(c):
    return c * 9 / 5 + 32

print(fahrenheit(20))
print(fahrenheit(100))
---
68.0
212.0
```
Formeln står på ett ställe. Upptäcker du ett fel rättar du en rad, inte tjugo.

## Skriva ut eller lämna tillbaka?
| | print | return |
| vem får värdet? | människan vid skärmen | programmet självt |
| går det att räkna vidare? | nej | ja |
| vad händer sedan? | funktionen fortsätter | funktionen är slut |
Kör du print på resultatet av en funktion utan return står det None. Då vet du genast vad som saknas.

::: Inifrån och ut
? Funktionen dubbla(x) returnerar 2 · x. Vad är dubbla(dubbla(3) + 1)?
dubbla(3) = 6
6 + 1 = 7
dubbla(7) = 14
= 14
:::

## Ordningen på argumenten
def rabatt(pris, procent) och ett anrop rabatt(20, 500) ger ett märkligt svar, eftersom 20 hamnar i pris. Python klagar inte. Du kan skriva rabatt(pris=500, procent=20) för att vara säker.

## Färdiga funktioner i moduler
```py
import math
import random
print(math.sqrt(144))
random.seed(1)
print(1 <= random.randint(1, 6) <= 6)
---
12.0
True
```
En modul är en låda med verktyg som andra har skrivit och testat. Med import hämtar du lådan.

## Hur stor får en funktion vara?
En tumregel är att den ska göra en sak och ha ett namn som är ett verb: rakna_moms, hitta_storst, visa_meny. Behöver du ordet och i namnet är det troligen två funktioner.

## Skriv tre hjälpare
Skriv en funktion som räknar om minuter till timmar och minuter, en som avgör om ett tal är jämnt och en som returnerar det längsta av två ord. Testa varje funktion med minst tre anrop, varav ett med ett udda värde som 0 eller ett tomt ord.
