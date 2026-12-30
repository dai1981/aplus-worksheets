## Pakk til hyttetur uten datamaskin
Å pakke for fem personer er mye på en gang. Slik tenker en programmerer:
| Steg | På hytteturen | I programmet |
| dele opp | mat, klær, ski, nøkler | små funksjoner |
| finne mønster | alle trenger det samme undertøyet | en løkke |
| forenkle | fargen på lua spiller ingen rolle | bare viktige data |
| lage algoritme | lista i riktig rekkefølge | koden |
Glemmer du nøkkelen, hjelper det ikke at resten var perfekt. Rekkefølgen og fullstendigheten teller.
## Presis nok for en robot?
«Smør på en skive» er ikke en instruksjon for en maskin. Hvilken side? Med hva? Hvor mye? En algoritme må være **entydig**, og den må **ta slutt**.
!robot 6 4 1,4,U F2 TR F3 TR F1 goal=4,3 | Fram 2, høyre, fram 3, høyre, fram 1. Følg med fingeren.
Dreiingen flytter ikke roboten. Den snur bare nesa. Det er den vanligste feilen.
## Finn mønsteret
Roboten skal gå rundt en firkant: *fram 3, høyre, fram 3, høyre, fram 3, høyre, fram 3, høyre*. Åtte instruksjoner, men egentlig to som gjentas fire ganger. I Python:
```py
for side in range(4):
    print("fram 3, høyre")
---
fram 3, høyre
fram 3, høyre
fram 3, høyre
fram 3, høyre
```
For en sekskant endrer du 4 til 6 og svingen til 60 grader. Mønsteret er det samme.
## Abstraksjon: kartet som lyver med vilje
T-banekartet i Oslo viser rette linjer og jevne avstander. Virkeligheten er svingete. Kartet er likevel bedre for den som skal bytte tog, fordi alt som ikke hjelper, er tatt bort. For den som skal grave en tunnel, er det ubrukelig. *Formålet* bestemmer hva du kan stryke.
## Test med ekstreme tilfeller
Virker algoritmen når lista er tom? Når alle er like store? Når noen svarer med bokstaver? Gode programmerere leter etter måter å ødelegge sin egen løsning på.
## Menneskerobot
Bind for øynene på en venn, og styr hen gjennom klasserommet med bare *fram n*, *høyre* og *venstre*. Skriv programmet ferdig før første skritt. Krasjet dere? Rett bare én instruksjon om gangen, og prøv igjen. Hvor mange forsøk trengte dere?
