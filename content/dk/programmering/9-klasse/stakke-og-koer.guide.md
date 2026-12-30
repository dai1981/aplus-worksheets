## Pandekager og billetkø
Den sidste pandekage lander øverst og spises først: **stak**, LIFO. Den første i køen til Tivoli kommer ind først: **kø**, FIFO.
!cells 5 8 2* noidx | Stak med toppen til højre. pop giver 2, så 8, så 5.
```py
stak = []
stak.append(5); stak.append(8)
print(stak.pop())
from collections import deque
kø = deque([5, 8])
print(kø.popleft())
---
8
5
```
Samme tal ind, *forskelligt* tal ud. Det er hele forskellen.
## Følg med på papir
| Handling | Stak | Kø |
| ind 3 | 3 | 3 |
| ind 7 | 3 7 | 3 7 |
| ud | 3 | 7 |
| ind 1 | 3 1 | 7 1 |
Tegn hver linje. Gætter man i hovedet, taber man tråden efter fire skridt.
## Parenteser, der passer
Er `([ ])` skrevet rigtigt? Læg hver åbner på en stak. Møder du en lukker, skal den passe til den øverste. Er stakken tom til sidst, er alt i orden. Sådan opdager Python, at du mangler en parentes.
::: Tjek ( [ ) ]
? Læg ( på, læg [ på
Så kommer )
Øverst ligger [, og det passer ikke
= fejl
:::
## Fortryd
Hver ændring lægges på en stak. Ctrl + Z tager den øverste af og lægger den på *en anden* stak, så du kan fortryde, at du fortrød.
## Find dem i din telefon
Tilbagepilen er en stak. Beskeder, der venter på dækning, er en kø. Playlisten er en kø, men »afspil næste« springer foran. Lav en liste med fem apps, og skriv for hver, hvor der gemmer sig en stak eller en kø. Er du i tvivl, så spørg: Hvem kommer ud først?
## Hvem må springe over?
På skadestuen er det ikke den første, der kommer til, men den, der har mest brug for det. Det hedder en **prioritetskø**. Hvem bestemmer reglen, når et program styrer køen? Det er et valg, mennesker har truffet.
