## Två högar är lättare än en
Två redan sorterade korthögar går snabbt att väva ihop: jämför de översta och ta den minsta. Hela knepet i samsortering är att dela så länge att varje hög bara har ett kort. En hög med ett kort är alltid sorterad.

!pic sed-samsort de,re | Neråt delas listan, sedan vävs den ihop igen.
```py
def samsort(t):
    if len(t) <= 1:
        return t
    m = len(t) // 2
    a, b = samsort(t[:m]), samsort(t[m:])
    ut = []
    while a and b:
        ut.append(a.pop(0) if a[0] <= b[0] else b.pop(0))
    return ut + a + b

print(samsort([6, 2, 8, 3, 7, 1]))
---
[1, 2, 3, 6, 7, 8]
```
Tecknet <= gör sorteringen stabil. Med < hamnar lika värden från höger hög först. pop(0) är valt för tydlighet; en snabb version använder två index.

## Varför n log n?
På varje nivå rörs alla n element en gång. Antalet nivåer är hur många gånger n går att halvera. För 1 024 element är det 10 nivåer, alltså ungefär 10 000 steg. Urvalssortering behöver mer än en halv miljon jämförelser.

## Quicksort: välj en vakt
Välj ett värde som pivot. Mindre går till vänster, större till höger. Upprepa i varje grupp. Inget behöver vävas ihop, för allt hamnar rätt direkt.

::: En partition
? Pivoten är 5 i listan 7, 2, 9, 5, 1, 4. Vilka hamnar till vänster och höger?
Mindre än 5: 2, 1, 4
Större än 5: 7, 9
= 2, 1, 4 sedan 5 sedan 7, 9. Femman står nu på sin slutliga plats.
:::

## Värsta fallet
Är listan redan sorterad och du alltid tar första värdet som pivot blir den ena sidan tom varje gång. Då blir det O(n²). Välj slumpmässigt eller ta medianen av tre, så händer det nästan aldrig.

| | Samsortering | Quicksort |
| i genomsnitt | O(n log n) | O(n log n) |
| värsta fall | O(n log n) | O(n²) |
| extra minne | en lika stor lista | lite, för anropen |
| stabil | ja | normalt nej |

## Vad använder Python?
sorted bygger på en blandning av insättning och sammanslagning som letar efter delar som redan ligger i ordning. För verkliga data, som ofta är halvsorterade, är det mycket snabbt. Skriv egna algoritmer för att förstå, men använd sorted i ditt projekt.

## Går det att slå n log n?
Inte med jämförelser. Men sorterar du heltal mellan 0 och 100 kan du räkna hur många det finns av varje och skriva ut dem i ordning. Det kallas räknesortering och går på O(n).

## Övning: fyra kortlekar
Ta 16 kort. Sortera dem med samsortering på bordet och räkna jämförelserna. Gör om med insättning. Skriv en förutsägelse för 32 kort och pröva den.
