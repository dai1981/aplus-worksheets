## Het boek dat zoek was
In een schoolbibliotheek staat in één grote lijst: titel, schrijver, lener, telefoonnummer, inleverdatum. Verhuist een leerling van telefoonnummer, dan moet je acht rijen aanpassen, en één vergeet je. Vanaf dan staan er twee nummers en weet niemand welk klopt. Een goede database slaat elk feit **één keer** op.

Dat kan door de lijst te splitsen en de stukken met sleutels te verbinden.
!pic nld-databank | De verwijzende sleutel wijst precies één rij in de andere tabel aan.

## Schrijven in de ene volgorde, uitvoeren in de andere

| Je schrijft | De database doet |
| SELECT | stap 4: kies de kolommen |
| FROM | stap 1: pak de tabel |
| WHERE | stap 2: gooi rijen weg |
| GROUP BY | stap 3: maak stapels |
| ORDER BY | stap 5: zet op volgorde |

Lees een query daarom vanaf FROM. Het verklaart ook waarom je in WHERE geen COUNT mag gebruiken: op dat moment zijn er nog geen stapels. Een voorwaarde over stapels schrijf je met HAVING.

## Eén tabel, drie vragen
Neem Uitlening(nr, boek, klas, dagen):

| nr | boek | klas | dagen |
| 1 | Oorlogswinter | 2A | 12 |
| 2 | Kruistocht | 2A | 30 |
| 3 | Oorlogswinter | 3B | 7 |
| 4 | De brief | 3B | 25 |

```sql
SELECT boek FROM Uitlening WHERE dagen > 21
SELECT COUNT(*) FROM Uitlening WHERE klas = '2A'
SELECT klas, MAX(dagen) FROM Uitlening GROUP BY klas
```
De eerste geeft Kruistocht en De brief. De tweede geeft 2. De derde geeft twee rijen: 2A met 30 en 3B met 25.

## Tabellen weer samenvoegen
```sql
SELECT Leerling.naam, Uitlening.boek
FROM Uitlening
JOIN Leerling ON Uitlening.leerlingnr = Leerling.nr
```
Vergeet je de regel met ON, dan plakt de database elke leerling aan elke uitlening.

::: Zonder voorwaarde
? Er zijn 28 leerlingen en 40 uitleningen. Hoeveel rijen krijg je als de koppeling ontbreekt?
Elke leerling komt bij elke uitlening.
28 × 40 = 1120.
= 1120 rijen, bijna allemaal onzin
:::

## Leeg is geen nul
Is een veld onbekend, dan staat er NULL. `dagen = NULL` is nooit waar, ook niet voor lege velden. Gebruik `dagen IS NULL`. AVG slaat lege velden over, dus het gemiddelde van 10, leeg en 20 is 15 en geen 10.

## Eén aanhalingsteken te veel
Plakt een website wat jij typt zomaar in een query, dan kan een aanvaller zelf SQL meesturen. Dat heet **SQL-injectie**. De oplossing is om invoer als losse parameter door te geven, zodat de database hem nooit als opdracht leest.

## Plaats in het programma
Tabellen lezen en eenvoudige gegevens structureren horen bij domein C, Informatie. Zelf databases ontwerpen en bevragen is een eigen keuzethema.

## Ontwerp een database voor je sportclub
Schrijf eerst alles op één vel wat de club wil weten: leden, teams, trainingen, contributie. Zoek dan dingen die dubbel staan en splits. Onderstreep in elke tabel de primaire sleutel en teken pijlen voor de verwijzingen. Bedenk drie vragen en kijk of je ontwerp ze aankan.
