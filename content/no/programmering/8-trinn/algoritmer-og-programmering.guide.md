## Alt er bygd av tre klosser
Du står opp, spiser, går: *sekvens*. Er det snø, tar du spark: *seleksjon*. Du sparker fra til du er framme: *iterasjon*. Selv et avansert spill er ikke laget av noe mer.
## Et valg med tre utganger
```py
temp = -8
if temp > 10:
    print("Sykle")
elif temp > -5:
    print("Gå")
else:
    print("Ta sparken")
---
Ta sparken
```
Python leser ovenfra og kjører den *første* blokka som passer. Bytter du om de to første testene, blir det aldri sykling. Prøv!
## Følg variabelen
```py
penger = 0
for uke in range(1, 5):
    penger = penger + 50 * uke
print(penger)
---
500
```
| uke | legges til | penger etterpå |
| 1 | 50 | 50 |
| 2 | 100 | 150 |
| 3 | 150 | 300 |
| 4 | 200 | 500 |
En slik **sporingstabell** på papir finner flere feil enn å stirre på koden.
## Når vet du ikke hvor mange ganger?
Vet du antallet på forhånd: `for`. Skal det gå *til noe skjer*: `while`.
```py
hoyde = 100
antall = 0
while hoyde > 10:
    hoyde = hoyde / 2
    antall = antall + 1
print(antall)
---
4
```
Ballen mister halve høyden for hvert sprett. Glemmer du å endre `hoyde`, tar det aldri slutt.
## Flytskjema
!chart Start ; /Les_alder ; ?alder_<_16 => Barnebillett => Voksenbillett ; End | Romben har alltid to utganger.
## Innrykket er ikke pynt
I Python bestemmer mellomrommene hva som hører til løkka. Flytter du `print` fire hakk inn, skrives det ut hver runde.
## Er lik eller får verdien?
Ett likhetstegn *gir* en verdi, to likhetstegn *spør*. `if svar = 5:` stopper programmet med en gang, og det er bra, for da ser du feilen. Skriv `if svar == 5:`. Du kan også bruke `!=` for «er ikke lik».
## Gjett tallet
Lag et spill der datamaskinen velger et tall fra 1 til 100 og svarer «høyere» eller «lavere». Tell forsøkene. Når det virker, snu det: Du velger tallet, og *programmet* gjetter. Hvilken strategi bruker det for alltid å klare det på sju forsøk?
