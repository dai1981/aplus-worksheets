## De kas van het klassenuitje
Je bent penningmeester van klas 1c. Op een papiertje reken je alles met de hand uit, en dan wordt de bus € 30 duurder. Alles opnieuw. In een spreadsheet verander je één cel en de rest rekent zichzelf uit. Dat is het verschil tussen een getal **typen** en een getal **laten uitrekenen**.

| | A | B | C | D |
| 1 | wat | prijs | aantal | totaal |
| 2 | bus | 330 | 1 | 330 |
| 3 | zwembad | 6 | 28 | 168 |
| 4 | friet | 3 | 28 | 84 |
| 5 | samen | | | 582 |

In D3 staat geen 168, maar `=B3*C3`. In D5 staat `=SOM(D2:D4)`. De spreadsheet laat de uitkomst zien, de formulebalk toont wat eronder zit.

## Lees een formule van binnen naar buiten
`=SOM(D2:D4)` lees je zo: neem alle cellen van D2 tot en met D4 en tel ze op.
- De **dubbele punt** betekent “tot en met”.
- De **puntkomma** betekent “en ook”: `=SOM(D2;D4)` telt alleen de bus en de friet op.
- In sommige programma’s staan de functies in het Engels: SUM, AVERAGE, COUNTIF. De taal kun je bij de instellingen veranderen.

## Naar beneden slepen
Typ in D2 `=B2*C2` en sleep het hoekje van de cel omlaag. Dan komt in D3 vanzelf `=B3*C3`. De formule onthoudt niet “B2”, maar “twee vakjes naar links”. Daarom schuift hij mee.

## Foutmeldingen zijn aanwijzingen

| Je ziet | Wat er vaak aan de hand is |
| `#DEEL/0!` | je deelt door nul of door een lege cel |
| `#WAARDE!` | er staat tekst waar een getal moet staan |
| `#NAAM?` | typefout in de functie, zoals `=SMO(A1:A4)` |
| `########` | niets mis: de kolom is te smal |

Typ in een getalcel alleen het getal. Met `28 leerlingen` kan de computer niet rekenen. Zet het woord in de kop van de kolom en kies het euroteken bij de celopmaak.

## Data wordt informatie
::: Hoeveel moet iedereen betalen?
? Het uitje kost € 582. Er gaan 28 leerlingen mee en in de kas zit nog € 22. Welke formule gebruik je?
Er moet nog betaald worden: 582 − 22 = 560.
Per persoon: 560 : 28 = 20.
Als de kas in B7 staat: =(D5-B7)/28.
= € 20 per leerling
:::

De losse bedragen zijn data. “Iedereen betaalt € 20” is informatie: daar kun je iets mee beslissen.

!graph 100 400 bus:330 zwembad:168 friet:84 | In één blik: de bus is het duurst. Dáár kun je het meest besparen.

## Bouw je eigen blad
Houd een week bij hoeveel minuten je per dag op je telefoon zit. Zet de dagen in kolom A en de minuten in kolom B. Laat het blad het totaal, het gemiddelde en de hoogste dag uitrekenen. Verander daarna één dag en kijk welke cellen meebewegen.
