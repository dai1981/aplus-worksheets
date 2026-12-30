## Är en, eller har en?
Säg meningen högt. ”En elcykel är ett fordon” låter rätt: arv. ”En bil är en motor” låter galet, men ”en bil har en motor” stämmer: komposition. Den lilla kontrollen räddar dig från de flesta konstiga klassträd.

!pic sed-klasser su,pi,ov | Pilen pekar från subklassen mot superklassen.

## Samma anrop, olika beteende
```py
class Fordon:
    def __init__(self, namn, dygn):
        self.namn = namn
        self.dygn = dygn
    def pris(self, dagar):
        return self.dygn * dagar

class Elcykel(Fordon):
    def __init__(self, namn, dygn, laddning):
        super().__init__(namn, dygn)
        self.laddning = laddning
    def pris(self, dagar):
        return super().pris(dagar) + self.laddning

for f in [Fordon("Kajak", 300), Elcykel("Elcykel", 400, 50)]:
    print(f.namn, f.pris(2))
---
Kajak 600
Elcykel 850
```
Loopen vet inte vilken sorts fordon den har framför sig, och det behöver den inte. Det är polymorfism: ett gemensamt namn, flera beteenden.

## Hur letar Python?
Först i objektets egen klass, sedan i superklassen, sedan i dess superklass och till sist i object. Första träffen gäller. super() betyder ”börja leta ett steg upp”.

::: Vad skrivs ut?
? A har metoderna f, som returnerar self.g(), och g, som returnerar 1. B ärver A och skriver över g så att den returnerar 2. Vad är B().f()?
f finns inte i B, så den hämtas från A.
self är ett B-objekt, så self.g() letar i B först.
= 2
:::

## Glömt super
Skriver subklassen en egen konstruktor körs inte superklassens. Attributen därifrån saknas, och felet kommer först när någon använder dem. Anropa super().__init__ på första raden.

## Abstrakta klasser
En klass Figur kan kräva att alla subklasser har area, utan att själv kunna räkna ut någon. I Python används modulen abc för det. Försöker du skapa ett objekt av den abstrakta klassen säger Python ifrån direkt.

| Frågan | Arv | Komposition |
| hur starkt hör de ihop? | mycket starkt | löst |
| byta del under körning | nej | ja |
| risk | ändringar uppe slår igenom överallt | mer kod för att skicka vidare |

## Liskovs test
Kan du byta ut superklassen mot subklassen var som helst utan att något går sönder? En kvadrat som ärver från rektangel fallerar om någon ändrar bara bredden. Då är arvet fel, även om matematiken säger att varje kvadrat är en rektangel.

## Övning: djurparken utan if
Skriv klasser för tre djur med metoden mat() och en funktion som räknar ut dagens foderkostnad för en blandad lista. Funktionen får inte innehålla något if. Lägg till ett fjärde djur. Hur många gamla rader behövde ändras?
