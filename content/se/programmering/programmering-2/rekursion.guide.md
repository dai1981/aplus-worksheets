## Tornet i Hanoi
Flytta alla skivor till en annan pinne, en i taget, och lägg aldrig en större på en mindre. Med åtta skivor verkar det hopplöst att planera. Med rekursion räcker tre meningar: flytta de sju översta åt sidan, flytta den största, flytta tillbaka de sju.
```py
def hanoi(n, fran, till, via):
    if n == 0:
        return 0
    a = hanoi(n - 1, fran, via, till)
    b = hanoi(n - 1, via, till, fran)
    return a + 1 + b

print([hanoi(n, "A", "C", "B") for n in range(1, 7)])
---
[1, 3, 7, 15, 31, 63]
```
Varje skiva till fördubblar arbetet och lägger till ett. Antalet flyttningar för n skivor är alltså 2ⁿ − 1.

## Läs komplexiteten ur koden
| Mönster | Anrop | Ordo |
| ett anrop med n − 1 | en rak kedja | O(n) |
| ett anrop med n // 2 | halveras | O(log n) |
| två anrop med n − 1 | fördubblas varje nivå | O(2ⁿ) |
| två anrop med n // 2 och O(n) arbete | samma mängd per nivå | O(n log n) |

## Bakåtspårning
Rekursion är också ett sätt att prova alla val. Gör ett val, gå vidare, och ångra om det inte ledde fram.
```py
def delmangder(t):
    if t == []:
        return [[]]
    utan = delmangder(t[1:])
    return utan + [[t[0]] + d for d in utan]

print(len(delmangder([1, 2, 3, 4])))
print(delmangder([1, 2]))
---
16
[[], [2], [1], [1, 2]]
```
För varje element finns två val: med eller utan. Därför blir det 2 upphöjt till antalet.

::: Hur många anrop?
? T(n) = T(n − 1) + T(n − 2) + 1 med T(0) = T(1) = 1. Hur många anrop gör fib(5)?
T(2) = 1 + 1 + 1 = 3
T(3) = 3 + 1 + 1 = 5
T(4) = 5 + 3 + 1 = 9
T(5) = 9 + 5 + 1 = 15
= Femton, för ett svar som en loop hittar på fyra varv.
:::

## Ömsesidig rekursion
Två funktioner kan anropa varandra: jamn(n) frågar udda(n − 1) som frågar jamn(n − 2). Det dyker upp i tolkar för programspråk, där ett uttryck innehåller termer som innehåller uttryck.

## Från rekursion till egen stack
Allt som rekursion gör kan skrivas med en loop och en stack du sköter själv. Det är nyttigt när djupet kan bli stort, till exempel för mappar i mappar på en stor server. Python optimerar inte bort svansanrop, så gränsen på ungefär tusen nivåer gäller även för enkla kedjor.

## Bevisa att den stämmer
Visa först att basfallet är rätt. Anta sedan att svaret är rätt för n − 1 och visa att det då blir rätt för n. Känner du igen det? Det är induktionsbevis från Matematik 5, i arbetskläder.

## Övning: växla en hundralapp
På hur många sätt kan du växla 20 kronor med mynt på 10, 5, 2 och 1? Beskriv valet för det största myntet: använd det en gång till, eller använd det aldrig mer. Skriv funktionen och kontrollera för hand med 5 kronor, där svaret är 4.
