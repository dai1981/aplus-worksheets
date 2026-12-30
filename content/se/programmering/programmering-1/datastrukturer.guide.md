## Rätt låda för rätt sak
Du kan ha skruvar i en kastrull, men det blir besvärligt i längden. En datastruktur är ett sätt att ordna data så att det du gör oftast går lätt.

| Du behöver ofta … | Välj |
| nå element nummer i | lista |
| ta det senaste | stack |
| ta det äldsta | kö |
| slå upp på ett namn | ordbok |
| hålla allt i ordning medan du lägger till | sökträd |
| lägga till och ta bort först | länkad lista |

## Länkad lista: skattjakten
!pic sed-lankad hu,pe,sl | Varje nod vet bara var nästa finns.
Som en skattjakt med lappar: du kan inte hoppa till lapp nummer åtta, du måste följa alla före. Å andra sidan räcker det att ändra två lappar för att lägga till ett stopp mitt i.

::: Hur många pekare följs?
? En länkad lista har 200 noder. Du vill läsa den femtionde. Hur många pekare följer du från den första noden?
Från nod 1 till nod 2 är det en pekare.
50 − 1 = 49
= 49. I en vanlig lista är det ett enda steg.
:::

## Räkna om stackar och köer i kod
```py
from collections import deque
stack, ko = [], deque()
for x in "ABC":
    stack.append(x)
    ko.append(x)
print(stack.pop(), ko.popleft())
print(stack, list(ko))
---
C A
['A', 'B'] ['B', 'C']
```
Att ta bort först i en vanlig lista med pop(0) tvingar alla andra element att flytta ett steg. Med tusentals element märks det.

## Abstrakt eller konkret
Stack är en abstrakt datatyp: den säger vad man kan göra (push, pop, titta överst) men inte hur. En lista eller en länkad lista är det konkreta bygget. Den som använder stacken behöver inte veta vilket.

## Sökträdet i kapplöpning
Ett balanserat träd med en miljon värden är ungefär 20 nivåer högt. Tjugo jämförelser hittar rätt. Sätter du däremot in värdena i sorterad ordning blir trädet en lång rad, och du kan få följa en miljon noder.

## Fallstudie: bakåt och framåt
En webbläsare behöver två stackar. När du klickar på en länk läggs den gamla sidan på bakåtstacken och framåtstacken töms. När du trycker bakåt flyttas sidan till framåtstacken. Spela upp det med lappar så ser du varför framåtknappen blir grå när du följer en ny länk.

## Övning: akutmottagningen
Patienter kommer i en viss ordning men de sjukaste ska först in. Räcker en kö? Föreslå en struktur, och beskriv vad som händer när två är lika sjuka.
