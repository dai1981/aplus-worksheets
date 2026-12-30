## Tre sätt att styra en dag
Först vaknar du, sedan äter du, sedan cyklar du: det är en sekvens. Regnar det tar du bussen i stället: ett val. På cykeln trampar du om och om igen tills du är framme: en upprepning. Fler byggstenar än så finns det inte, inte ens i de största programmen.

## Ett val i Python
```py
grader = -4
if grader < 0:
    print("Ta på mössan")
elif grader < 15:
    print("Jacka räcker")
else:
    print("T-tröja")
---
Ta på mössan
```
Datorn frågar uppifrån och ner. Vid det första ja kör den blocket och hoppar över resten, även om fler villkor också hade stämt.

## En loop som samlar
```py
summa = 0
for i in range(1, 6):
    summa = summa + i
print(summa)
---
15
```
| Varv | i | summa efteråt |
| 1 | 1 | 1 |
| 2 | 2 | 3 |
| 3 | 3 | 6 |
| 4 | 4 | 10 |
| 5 | 5 | 15 |
Rita en sådan tabell varje gång du undrar vad en loop gör. Den avslöjar fel som ögat missar.

## range stannar ett steg för tidigt
range(1, 6) ger 1, 2, 3, 4 och 5. Tänk på 6 som skylten där vägen är avstängd: du når fram till den men går inte förbi.

::: Hur många varv?
? Hur många gånger körs for i in range(3, 10)?
Första värdet är 3 och det sista är 9.
10 − 3 = 7
= Sju varv.
:::

## Samma algoritm som bild
!chart Start ; /Läs_grader ; ?grader_<_0 => Ta_på_mössan => Gå_ut ; End | En romb har alltid två utgångar.
Rita först, skriva sedan: då upptäcker du valet du glömt innan det sitter fast i koden.

## Indraget betyder något
I Python visar mellanslagen i början av raden vad som hör till loopen. Flyttar du print(summa) fyra steg åt höger skrivs summan ut fem gånger i stället för en.

## Utmaning: jämna tal
Ändra loopen så att den bara adderar 2, 4, 6, 8 och 10. Försök på två sätt: med ett if inuti loopen och med ett tredje tal i range. Båda ska ge 30.
## Hur vet man att programmet är rätt?
Prova alltid med värden precis på gränsen. I temperaturprogrammet är 0 och 15 mest intressanta: ska 0 grader ge mössa eller jacka? Bestäm först vad du vill, kör sedan och jämför.
