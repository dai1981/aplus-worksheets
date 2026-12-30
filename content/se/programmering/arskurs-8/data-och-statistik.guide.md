## Lönen på företaget
I ett litet företag tjänar fyra anställda 30 000 kronor i månaden och chefen 130 000. ”Hos oss är medellönen 50 000”, säger annonsen. Det är sant, och ändå tjänar ingen av dem så mycket.

::: Kontrollera annonsen
? Räkna ut medelvärde och median för 30 000, 30 000, 30 000, 30 000 och 130 000.
Summan: 4 · 30 000 + 130 000 = 250 000
250 000 : 5 = 50 000
Det mittersta värdet är 30 000.
= Medelvärdet är 50 000 men medianen är 30 000.
:::
Ett enda extremvärde drar iväg medelvärdet. Medianen rör sig knappt.

## Välj rätt mått
| Du vill veta | Använd |
| vad alla skulle få om man delade lika | medelvärde |
| hur det är för den i mitten | median |
| vad som är vanligast, även för ord | typvärde |
| hur utspritt det är | variationsbredd |

## Jämnt antal värden
Med sex värden finns ingen ensam mitt. Ta de två i mitten och räkna ut deras medelvärde. För 3, 5, 8, 10, 11 och 20 blir medianen 9, ett tal som inte ens finns med i listan.

## Låt Python räkna
```py
steg = [6200, 8100, 3900, 12400, 7400]
steg.sort()
print(steg)
print(sum(steg) // len(steg), steg[len(steg) // 2])
---
[3900, 6200, 7400, 8100, 12400]
7600 7400
```
Glöm inte sort. Utan sorterad lista är det mittersta elementet bara ett slumpmässigt värde.

## Diagram som luras
!graph 10 40 åk_7:32 åk_8:35 åk_9:38 | Med axeln från noll syns att skillnaderna är små.
Börjar axeln i stället på 30 ser åk 9 ut att ha fyra gånger så mycket som åk 7. Titta alltid på axeln innan du tror på staplarna.

## Lås en cell när du kopierar
Växelkursen står i A1. Skriver du `=B2*A1` och drar neråt blir nästa rad `=B3*A2`, och A2 är tom. Skriv `=B2*$A$1` så stannar kursen kvar.

## Städa innan du räknar
Leta efter tomma rutor, dubbletter, fel enhet och skrivfel som ”1o” med bokstaven o. Skriv ner vad du tog bort och varför, annars kan ingen kontrollera ditt arbete.

## Mät något själv
Räkna antalet meddelanden du får per dag i en vecka. Räkna ut alla fyra måtten. Vilket beskriver din vecka mest rättvist? Skriv två meningar som motiverar valet.
