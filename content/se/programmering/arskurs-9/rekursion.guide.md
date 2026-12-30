## Spegeln i hissen
Står du mellan två speglar ser du dig själv, och en mindre du bakom, och en ännu mindre bakom den. Så känns rekursion. Skillnaden är att en riktig rekursion måste ta slut, och slutet kallas basfall.

## Hur många ryms i trapphuset?
Du står på översta våningen och vill veta hur många som bor i huset. Du frågar grannen under: ”hur många bor det från dig och neråt?” Grannen frågar i sin tur vidare. Den på bottenvåningen svarar direkt. Sedan går svaren uppåt, och varje våning lägger till sina egna.
```py
def boende(hus):
    if hus == []:
        return 0
    return hus[0] + boende(hus[1:])

print(boende([3, 1, 4, 2]))
---
10
```

## Ner och upp igen
!pic sed-anropsstack | Överst ligger det anrop som blir klart först.
| Anrop | Väntar på | Får tillbaka |
| boende([3, 1, 4, 2]) | 7 | 10 |
| boende([1, 4, 2]) | 6 | 7 |
| boende([4, 2]) | 2 | 6 |
| boende([2]) | 0 | 2 |

## Tre kontrollfrågor
1. Finns ett basfall som svarar utan nytt anrop?
2. Blir problemet mindre varje gång?
3. Når det verkligen basfallet, även för 0 och tomma listor?

::: Upphöjt till på nytt sätt
? p(n) = 2 · p(n − 1) och p(0) = 1. Vad är p(5)?
p(1) = 2
p(2) = 4
p(3) = 8
p(4) = 16
p(5) = 32
= 32, alltså 2 upphöjt till 5.
:::

## När stacken tar slut
Utan basfall fortsätter anropen tills Python säger RecursionError efter ungefär tusen nivåer. Det är en skyddsspärr, annars skulle minnet fyllas.

## Loop eller rekursion?
Allt går att skriva på båda sätten. En summa blir oftast tydligast med en loop. Mappar i mappar, släktträd och fraktaler beskriver sig själva med rekursion, för där har delen samma form som helheten.

## Rita en snöflinga
Rita en liksidig triangel med sidan 9 cm. Dela varje sida i tre lika delar och bygg en mindre triangel på den mittersta delen. Gör samma sak med de nya sidorna. Figuren har 3 sidor från början och 12 efter första steget. Hur många har den efter nästa?
