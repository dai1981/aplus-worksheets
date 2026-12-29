## Een mot in de machine
In 1947 zat er een echte mot klem in een computer op een Amerikaanse universiteit. De technici plakten hem in het logboek. Een fout heette al langer een *bug*, maar sindsdien vertelt iedereen dit verhaal. **Debuggen** is dus: het beestje zoeken. Niemand schrijft foutloze code. Goede programmeurs vinden hun fouten alleen sneller.

## Drie soorten, drie aanpakken

| Soort | Wanneer merk je het? | Aanpak |
| syntaxfout | vóór de start | lees de regel letter voor letter |
| runtime-fout | halverwege stopt het | kijk naar de laatste regel van de melding |
| logische fout | nooit vanzelf | testen met bekende antwoorden |

## Lees de melding van onder naar boven
De onderste regel zegt wat er mis is, de regel erboven waar. Dit zijn de bekendste:
- `SyntaxError`: vaak ontbreekt een haakje, aanhalingsteken of dubbele punt. Klopt de regel? Kijk dan één regel hoger.
- `NameError`: een naam die Python niet kent. Typefout, of je gebruikt hem te vroeg.
- `TypeError`: je telt tekst en een getal bij elkaar op.
- `IndexError`: de lijst is korter dan je dacht.
- `IndentationError`: te veel of te weinig spaties.

## Een speurtocht
Dit programma moet het gemiddelde van de cijfers 6, 8 en 7 geven. Dat is 7.
```py n
cijfers = [6, 8, 7]
som = 0
for c in cijfers:
    som = c
print(som / 3)
---
2.3333333333333335
```
Geen foutmelding, wel onzin. Zet tijdelijk een print in de lus en volg de waarde.

| Ronde | c | som | verwacht |
| 1 | 6 | 6 | 6 |
| 2 | 8 | 8 | 14 |

In ronde 2 gaat het mis: de oude som wordt weggegooid. Regel 4 moet `som = som + c` zijn.

## Halveer het probleem
Bij een lang programma zet je halverwege een print. Klopt de waarde daar nog? Dan zit de fout in de tweede helft. Klopt hij al niet, dan in de eerste. Zo vind je in 64 regels de fout na hoogstens zes keer kijken.
!steps 64 ; 32 ; 16 ; 8 ; 4 ; 2 ; 1 | Elke keer valt de helft af.

## Test op de rand
::: Mag je mee in de achtbaan?
? De regel is: vanaf 1,20 meter. De code zegt: if lengte > 120. Met welke lengtes test je?
Een gewone kleine en een gewone grote: 100 en 150. Die gaan goed.
Precies op de grens: 120. De code zegt nee, de regel zegt ja.
= Test met 119, 120 en 121. Het moet >= 120 zijn.
:::

Test ook gekke invoer: een lege lijst, een negatief getal, een naam van één letter.

## Leg het uit aan een badeend
Veel programmeurs hebben een badeendje op hun bureau. Loop je vast, dan vertel je de eend regel voor regel wat de code doet. Halverwege hoor je jezelf iets zeggen wat niet klopt. Een klasgenoot mag ook.

## Verstop een bug
Schrijf een programma van hoogstens tien regels dat werkt. Verander dan één teken, zodat het wél loopt maar een verkeerde uitkomst geeft. Ruil met je buur. Wie vindt hem met de minste prints?
