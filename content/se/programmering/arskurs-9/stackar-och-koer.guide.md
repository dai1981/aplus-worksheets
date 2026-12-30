## Matsalen klockan tolv
!pic sed-kolapp ov,bo,fr | Brickorna till vänster, kön till höger.
Den som ställer brickor i ordning lägger nya överst, och du tar den översta. Den understa kanske inte används på hela veckan. Med människor vore det orättvist, så där gäller kö i stället: den som kom först äter först.

## Samma händelser, olika resultat
In kommer A, B och C, sedan tas ett element ut, sedan kommer D.
| | Ut kom | Kvar |
| stack | C | A, B, D |
| kö | A | B, C, D |

## I Python
```py
stack = []
stack.append("grundfärg")
stack.append("fönster")
stack.append("dörr")
print("Ångrar:", stack.pop())
print(stack)

from collections import deque
ko = deque(["Alva", "Bo"])
ko.append("Cia")
print("Nästa:", ko.popleft())
---
Ångrar: dörr
['grundfärg', 'fönster']
Nästa: Alva
```
Listan fungerar fint som stack. För köer finns deque, som är snabb i båda ändar.

## Stämmer parenteserna?
Läs uttrycket från vänster. Lägg varje öppnande parentes på stacken. Vid en stängande tar du bort den översta och kontrollerar att de är av samma sort.

::: Kontrollera ( [ ) ]
? Är parenteserna rätt placerade?
( läggs på stacken, sedan [.
Nu kommer ). Överst ligger [, som inte passar.
= Nej. Lika många av varje sort räcker inte, de måste också stängas i omvänd ordning.
:::

## Tom stack
Att göra pop på en tom stack är ett fel. I Python blir det IndexError. Fråga därför först: if stack: är falskt när listan är tom.

## Var gömmer de sig?
- Bakåtknappen i webbläsaren: stack.
- Utskrifter till skolans skrivare: kö.
- Funktioner som anropar funktioner: stack.
- Meddelanden som väntar på täckning: kö.
- Akuten på sjukhuset: varken eller, där går den sjukaste först. Det kallas prioritetskö.

## Vänd på ett ord
Skriv varje bokstav i ordet LAGER på en lapp och lägg lapparna i en stack. Plocka av dem en i taget. Vad står det? Prova med fler ord som blir nya ord baklänges och förklara varför en kö aldrig kan ge samma effekt.
