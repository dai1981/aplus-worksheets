## Tallerkener og skiheis
!pic nod-skiheis | Tallerkenen du satte på sist, tar du først. I heiskøen er det omvendt.
| | Stabel | Kø |
| regel | sist inn, først ut | først inn, først ut |
| legge til | push, øverst | enqueue, bakerst |
| ta ut | pop, øverst | dequeue, forrest |
| i datamaskinen | angre, tilbakeknapp | utskrift, billettsalg |
## Angre-knappen
```py
angre = []
tekst = ""
for ord in ["Hei ", "på ", "degg"]:
    angre.append(tekst)
    tekst = tekst + ord
tekst = angre.pop()
print(tekst + "deg")
---
Hei på deg
```
Før hver endring legges den gamle teksten på stabelen. «Angre» henter den øverste. Trenger programmet også «gjenta», bruker det *to* stabler.
## Billettkøen
```py
from collections import deque
ko = deque(["Ane", "Bo"])
ko.append("Cato")
print(ko.popleft(), "får billett.", len(ko), "venter.")
---
Ane får billett. 2 venter.
```
Med vanlig liste må `pop(0)` flytte alle de andre ett hakk. Med hundre tusen i kø merkes det. `deque` er laget for begge ender.
## Følg med på innholdet
Start tom: push 4, push 7, pop, push 1, push 9, pop, pop. Hva er igjen?
| Steg | Stabel (øverst til høyre) |
| push 4, push 7 | 4 7 |
| pop | 4 |
| push 1, push 9 | 4 1 9 |
| pop, pop | 4 |
## Parentesene stemmer
Kodeeditoren bruker en stabel for å finne manglende parenteser. Åpner en, push. Lukker en, pop og sjekk at typen passer. Er stabelen tom til slutt, er alt i orden. `([)]` avsløres med en gang.
## Prioritet
Legevakta er verken stabel eller kø. Den mest syke går først. Det heter **prioritetskø**. Er det rettferdig? Det avhenger av hva køen skal *oppnå*.
## Pop på tom stabel
Å ta fra en tom stabel gir IndexError. Sjekk `if angre:` før pop.
## Bygg nettleserens knapper
Skriv et program med to stabler: tilbake og fram. Kommandoene er «besøk X», «tilbake» og «fram». Hva skal skje med fram-stabelen når du besøker en *ny* side? Test i din egen nettleser, og se om dere valgte likt.
