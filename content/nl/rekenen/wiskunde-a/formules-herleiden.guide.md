## Een formule is een machine met een achterkant
Aan de voorkant stop je een getal in, aan de achterkant komt er een uit. Een drukker rekent K = 0,08n + 35 euro voor n posters. Bij n = 500 komt er € 75 uit. Maar je klant heeft € 115 en wil weten **hoeveel** posters dat zijn. Dan moet de machine achteruit.

!flow n ; · 0,08 ; + 35 ; K | Terug: eerst 35 eraf, dan delen door 0,08.

(115 − 35) : 0,08 = 1000 posters.

## Herleiden = de letter vrijmaken
Moet je dit twintig keer doen, dan is het handiger om de formule zelf om te bouwen.

::: Vrijmaken van n
? Herleid K = 0,08n + 35 tot de vorm n = aK + b
K − 35 = 0,08n
n = (K − 35) : 0,08 = 12,5K − 437,5
= n = 12,5K − 437,5
:::

Let op de laatste stap: je deelt **elke** term door 0,08, ook de 35.

## In elkaar schuiven
Vaak staan er twee formules in een opgave. Kosten K = 6q + 200 en vraag q = 500 − 20p. Wil je K uitdrukken in p, zet dan q tussen haakjes in de eerste: K = 6(500 − 20p) + 200 = 3200 − 120p. Zonder haakjes loopt het mis.

## Breuken in een formule
| Vorm | Eerste stap |
| y = {12//x} | beide kanten · x |
| y = {x + 3//5} | beide kanten · 5 |
| y = {4x//x + 1} | beide kanten · (x + 1) |

Bij de laatste krijg je xy + y = 4x. Breng alles met x naar één kant, haal x buiten haakjes: x(4 − y) = y, dus x = {y//4 − y}.

## Eenheden als leugendetector
Klopt G = v : 3,6 als v in km/u is en G in m/s? Vul 36 km/u in: 10 m/s. Ja. Controleer een herleide formule altijd met één paar getallen uit de oorspronkelijke. Bij de posters: n = 500 hoort bij K = 75, en 12,5 · 75 − 437,5 = 500.

## Wat vraagt het examen?
- *Bereken* betekent: laat de tussenstappen zien.
- *Toon aan* betekent: het eindantwoord is al gegeven, je levert de weg ernaartoe.
- *Algebraïsch* betekent: niet met de grafische opties van je rekenmachine.

Bij “toon aan” mag je het gegeven antwoord niet als start gebruiken.

## Bouw je eigen prijsmodel
Bedenk een product dat je op school zou verkopen. Schat de vaste kosten, de kosten per stuk en hoeveel je verkoopt bij een prijs p. Maak drie formules: kosten, opbrengst en winst, alle drie in p. Herleid ze zo ver mogelijk. Voor welke prijzen maak je geen verlies?
