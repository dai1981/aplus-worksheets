## Ordningen avgör
Elpriset ska delas in i lågt, normalt och högt. Testar du ”över 50” före ”över 200” fångas alla höga priser redan i första grenen. I en elif-kedja vinner det första sanna villkoret, så börja med det strängaste.
```py
def niva(ore):
    if ore > 200:
        return "högt"
    elif ore > 50:
        return "normalt"
    return "lågt"

print(niva(250), niva(200), niva(50))
---
högt normalt lågt
```
Lägg märke till gränserna: precis 200 är normalt och precis 50 är lågt. Bestäm sådant innan du skriver koden.

## while med en ingång och en utgång
!chart Start ; /Läs_kod ; ?kod_rätt => Lås_upp => Försök_igen ; End | Varje loop behöver en väg ut.
Tre saker måste finnas: ett startvärde före loopen, ett villkor och något i loopen som förändrar det. Saknas det tredje får du en evighetsloop.

## Nästlade loopar är multiplikation
```py
for rad in range(1, 4):
    for kol in range(1, 5):
        print(rad * kol, end=" ")
    print()
---
1 2 3 4 
2 4 6 8 
3 6 9 12 
```
Det inre blocket körs 3 · 4 = 12 gånger. Den ensamma print ligger i den yttre loopen och byter rad.

::: Trappan
? Yttre loopen är for i in range(5) och den inre for j in range(i). Hur många gånger körs det inre blocket?
i är 0, 1, 2, 3 och 4, och den inre går lika många varv.
0 + 1 + 2 + 3 + 4 = 10
= Tio gånger, inte 25.
:::

## break och continue
| Ord | Verkan |
| break | lämnar den innersta loopen helt |
| continue | hoppar till nästa varv |
| else efter loopen | körs bara om break aldrig hände |
Använd dem sparsamt. En läsare ska kunna se villkoret för att loopen slutar utan att leta igenom hela blocket.

## for eller while
Vet du antalet varv eller går igenom något färdigt väljer du for. Väntar du på något, till exempel ett rätt svar, passar while. Allt som for gör kan while göra, men du måste då själv sköta räknaren.

## Vanliga fel
- if x == 1 or 2: är alltid sant, eftersom 2 räknas som sant. Skriv x in (1, 2).
- Fel indrag efter en if gör att raden körs varje gång.
- Listan ändras medan loopen går igenom den, och element hoppas över.

## Övning: skidbacken
Skriv ut en triangel av stjärnor som är sju rader hög, först vänsterställd och sedan centrerad som en gran. Bestäm formeln för antalet mellanslag på rad n på papper innan du kodar.
