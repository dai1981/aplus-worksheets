## Första buggen satt på en teippbit
I en loggbok från 1947 finns en nattfjäril inklistrad. Den hade fastnat i ett relä i datorn Harvard Mark II, och operatörerna skrev att de hade hittat en riktig ”bug”. Ordet användes redan om tekniska fel, men berättelsen lever kvar. Dagens fel sitter sällan i reläer. De sitter i raderna vi skriver själva.

## Tre sorters fel
| Fel | När märks det? | Exempel |
| syntaxfel | innan något körs | if x = 3: |
| körtidsfel | mitt i körningen | 10 / 0 |
| logiskt fel | bara om du kontrollerar svaret | medel delat med fel antal |
Det sista är farligast, för datorn säger ingenting.

## Läs felmeddelandet nerifrån
```text
Traceback (most recent call last):
  File "kassa.py", line 7, in <module>
    print(priser[4])
IndexError: list index out of range
```
Sista raden säger vad som är fel, raden ovanför visar var. Felet kan ha uppstått tidigare: listan kanske blev för kort redan på rad 3.

## Spåra med penna
```py
summa = 0
for i in range(1, 4):
    summa = i
print(summa)
---
3
```
Summan borde bli 6. Tabellen avslöjar varför:
| i | summa borde vara | summa är |
| 1 | 1 | 1 |
| 2 | 3 | 2 |
| 3 | 6 | 3 |
Värdet skrivs över varje varv. Raden ska vara summa = summa + i.

## Sätt ut lampor i koden
Skriv en tillfällig print med både namn och värde, till exempel print("efter loopen:", summa). Fem oförklarade siffror på skärmen hjälper ingen.

::: Var letar du?
? Programmet är 40 rader. Utskriften på rad 20 är rätt, men svaret på rad 40 är fel.
Felet sitter efter rad 20.
Sätt nästa utskrift i mitten, på rad 30.
= Halvera sökområdet varje gång. Efter några utskrifter är du framme.
:::

## Ändra en sak i taget
Ändrar du tre rader och programmet börjar fungera vet du inte vilken som gjorde det. Dessutom kan de andra två ha skapat nya fel.

## Bugg i present
Skriv ett fungerande program på åtta rader och göm ett logiskt fel i det. Byt med en kompis. Den som hittar felet ska också säga vilket indata som avslöjade det.
