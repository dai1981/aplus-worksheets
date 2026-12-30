## Kassan som fick 0,30000000000000004
```py
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(abs(0.1 + 0.2 - 0.3) < 1e-9)
---
0.30000000000000004
False
True
```
Det är inget fel i Python. En float lagras binärt, och en tiondel blir i basen två lika oändlig som en tredjedel i basen tio. Jämför därför aldrig två float med `==`. Räknar du pengar kan du hålla dig till heltal i ören och dela först när beloppet ska visas.

## Vilken typ blir svaret?
| Uttryck | Värde | Typ |
| 14 / 2 | 7.0 | float |
| 15 // 4 | 3 | int |
| 15 % 4 | 3 | int |
| -7 // 2 | -4 | int |
| `2 ** 0.5` | 1.414… | float |
| `"ha" * 3` | "hahaha" | str |
Den fjärde raden överraskar många: // avrundar alltid neråt på tallinjen, inte mot noll.

## Prioritet från starkast till svagast
1. `**`
2. `*`, `/`, `//` och `%`
3. `+` och `-`
4. jämförelser
5. `not`, sedan `and`, sedan `or`

::: Räkna som tolken
? Vad är värdet av `17 - 3 * 2 ** 2 > 4 and not False`?
Potensen först: `2 ** 2` ger 4. Sedan 3 · 4 = 12
17 − 12 = 5
5 > 4 är sant, not False är sant.
= True
:::

## Lat utvärdering
and slutar läsa så fort något är falskt, or så fort något är sant. Det går att utnyttja:
```py
poang = []
if len(poang) > 0 and poang[0] > 50:
    print("bra start")
else:
    print("inga resultat ännu")
---
inga resultat ännu
```
Vänder du på villkoren kraschar programmet, eftersom poang[0] då läses innan längden har kontrollerats.

## Uttryck och sats
Ett uttryck har ett värde: 3 + 4, len(s), x > 2. En sats gör något: x = 3, if, while. Därför går print(x = 3) inte att använda som du kanske tror, medan print(x == 3) visar True eller False.

## Typomvandling i praktiken
input lämnar alltid text. int("3,5") och int("3.5") ger båda ValueError. Vill du godta svensk decimalkomma skriver du float(text.replace(",", ".")).

## Övning: växelkassan
Skriv ett program som tar ett belopp i hela kronor och räknar ut minsta antal 100-, 50- och 20-lappar samt mynt. Klarar du det utan ett enda if, bara med // och %?
