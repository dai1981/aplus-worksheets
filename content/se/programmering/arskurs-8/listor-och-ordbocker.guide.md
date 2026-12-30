## Kön till linbanan och nyckelskåpet
I kön spelar platsen roll: först, andra, sist. I nyckelskåpet på jobbet spelar platsen ingen roll, där letar du efter namnet på kroken. Python har båda: listor för ordning och ordböcker för uppslag.

## Varför börjar det på noll?
!cells Åre* Sälen Idre Björkliden | Index visar hur många steg du går från början.
Tänk att du står vid det första elementet. Hur många steg behöver du gå för att nå det? Noll. Därför är index 0 rätt, och det sista elementet i en lista med fyra har index 3.

```py
orter = ["Åre", "Sälen", "Idre", "Björkliden"]
print(orter[0], orter[-1])
print(orter[1:3])
orter.append("Tärnaby")
print(len(orter))
---
Åre Björkliden
['Sälen', 'Idre']
5
```

## Ändra, lägg till, ta bort
| Vad du vill | Rad |
| byta ut ett element | orter[1] = "Vemdalen" |
| lägga till sist | orter.append("Funäsdalen") |
| lägga in på plats 0 | orter.insert(0, "Kiruna") |
| ta bort det sista | orter.pop() |

## Räkna ord med en ordbok
```py
antal = {}
for ord in ["ja", "nej", "ja", "ja", "vet ej"]:
    antal[ord] = antal.get(ord, 0) + 1
print(antal)
---
{'ja': 3, 'nej': 1, 'vet ej': 1}
```
get(ord, 0) betyder: hämta talet om nyckeln finns, annars 0. Utan den kraschar programmet första gången ett nytt ord dyker upp.

::: Vad skrivs ut?
? pris = {"te": 20, "kaffe": 25} och sedan pris["te"] = 22. Vad är pris["te"] + pris["kaffe"]?
Nyckeln te fanns redan, så värdet byts ut.
22 + 25 = 47
= 47, och ordboken har fortfarande två nycklar.
:::

## Två namn på samma lista
Skriver du b = a får du ingen kopia, bara ett namn till på samma lista. Ändrar du b ändras även a. Vill du ha en egen lista skriver du b = a.copy().

## Snabba kontroller
- IndexError: du går utanför listan. Skriv ut len.
- KeyError: nyckeln finns inte. Kontrollera stavning och stor bokstav.
- Hakparenteser används både för listans index och ordbokens nyckel, men måsvingar skapar en ordbok.

## Bygg en busstidtabell
Gör en ordbok där linjenumret är nyckel och en lista med avgångstider är värde. Skriv en rad som visar den första avgången för linje 4 och en som lägger till en extra tur på kvällen.
