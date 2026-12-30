## Var ligger nyckeln till skåp 31?
!pic sed-hash ny,ha | Räkna ut platsen i stället för att leta.
Skolan har sju krokar. Vaktmästaren delar skåpnumret med sju och hänger nyckeln på kroken som resten anger. När någon frågar efter 31 räknar hen 31 = 4 · 7 + 3 och går raka vägen till krok 3.

## När två vill ha samma krok
31 och 38 ger båda resten 3. En kollision är inget fel, den är oundviklig när nycklarna är fler än platserna. Två lösningar:

| Metod | Så går det till | Att tänka på |
| öppen adressering | ta nästa lediga plats | borttagna platser måste märkas |
| kedjning | en liten länkad lista på varje plats | långa kedjor gör uppslag långsamma |

::: Fyll i tabellen
? Sju platser, h(x) = x mod 7, nästa lediga vid krock. Lägg in 15, 22, 8 och 30.
15 mod 7 = 1, ledig.
22 mod 7 = 1, upptagen, alltså plats 2.
8 mod 7 = 1, upptagen, 2 också, alltså plats 3.
30 mod 7 = 2, upptagen, 3 också, alltså plats 4.
= Platserna 1, 2, 3 och 4. Så uppstår klumpar.
:::

## Fyllnadsgraden
Är 6 av 8 platser fyllda är fyllnadsgraden 0,75. Blir den för hög tar uppslagen längre tid. Då skapas en större tabell och alla nycklar räknas om, för resten vid division ändras när antalet platser ändras.

## En nod i Python
```py
class Nod:
    def __init__(self, varde, nasta=None):
        self.varde = varde
        self.nasta = nasta

def visa(n):
    while n:
        print(n.varde, end=" -> ")
        n = n.nasta
    print("None")

start = Nod(4, Nod(9, Nod(18)))
start.nasta.nasta = Nod(12, start.nasta.nasta)
visa(start)
---
4 -> 9 -> 12 -> 18 -> None
```
Högra sidan räknas ut först, så den nya noden hinner peka på 18 innan 9 börjar peka på 12. Gör du det i fel ordning tappar du resten av listan.

## Vad kostar det?
| Operation | Lista | Länkad lista | Hashtabell |
| hämta nummer i | O(1) | O(n) | finns inte |
| lägg till först | O(n) | O(1) | O(1) i genomsnitt |
| finns värdet? | O(n) | O(n) | O(1) i genomsnitt |

## Vad får vara nyckel?
En nyckel får inte ändras efter att den lagts in, för då pekar hashvärdet på fel plats. Därför duger strängar, tal och tupler men inte listor. Försöker du ändå säger Python unhashable type.

## Hashning av lösenord är något annat
För lösenord används särskilda, långsamma hashfunktioner som inte går att räkna baklänges. En snabb rest vid division är lysande för uppslag men värdelös som skydd.

## Övning: klassens födelsedagar
Använd dagen i månaden mod 7 som hashfunktion för tio personer. Rita tabellen med kedjning. Hur lång blev den längsta kedjan? Prova sedan mod 11 och jämför.
