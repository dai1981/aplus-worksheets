## Kartruter
!turkart 7x5 hytte:B1 varde:F4 B1>F1>F4 | Fra hytta til varden: 4 til høyre, 3 opp.
Hver rute har en adresse med bokstav og tall. Du leser bortover først, og så oppover. Alle de korteste veiene fra B1 til F4 er sju ruter lange. Tegn to andre!
## Et program i ord
En robot utfører beskjedene i den rekkefølgen de står.
```
gjenta 4 ganger
  gå 1 til høyre
gjenta 3 ganger
  gå 1 opp
```
Med **løkka** «gjenta» slipper vi å skrive den samme linja sju ganger. Er det bare én av linjene som skal gjentas? Se på innrykket: Det som står lenger inn, hører til løkka.
## Hvis noe skjer
Et program kan også ta valg: «Hvis det er stein foran deg, snu til høyre. Ellers gå fram.» Da virker det samme programmet på mange kart. Du bruker slike regler selv: Hvis det regner, ta på støvler.
## Snu er ikke å gå
«Snu 90° til venstre» endrer bare hvilken vei roboten ser. Høyre og venstre følger *roboten*, ikke deg. Når den går mot deg, er dens venstre på din høyre side.
## Feilsøking
::: Hvor havner den?
? Start i C2. Programmet: 2 opp, 1 til venstre, 1 ned.
C2 → C4 → B4 → B3
= B3
:::
Den som skulle til B4, har én beskjed for mye. Fjern den siste. Gå alltid gjennom steg for steg før du endrer noe.
## Rekkefølgen teller
Ta på sokker, så sko. Motsatt går det ikke så bra. På et tomt kart spiller det ingen rolle om du går opp eller bortover først. Men er det ei tjønn i veien, betyr rekkefølgen alt.
## Smørbrødprogrammet
Skriv en nøyaktig oppskrift på å smøre ei skive med brunost. La en annen følge den *helt* bokstavelig. Sto det at posen skulle åpnes? Rett opp programmet til det virker, og tell hvor mange linjer du måtte legge til.
