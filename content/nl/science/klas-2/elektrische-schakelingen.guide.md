## Water als vergelijking

Denk aan een rondgepompte waterleiding.

| Water | Elektriciteit |
| pomp | batterij: spanning U in volt |
| liters per seconde | stroomsterkte I in ampère |
| nauwe buis | weerstand R in ohm |

De stroom wordt **niet opgebruikt** in een lampje. Er komt evenveel uit als erin gaat. Wat het lampje afgeeft, is energie.

## Serie en parallel

| | Serie | Parallel |
| stroom | overal gelijk | verdeelt zich over de takken |
| spanning | verdeelt zich | in elke tak gelijk |
| één lampje kapot | alles uit | de rest blijft aan |

!draw 340 130 ; - 20,30 150,30 150,100 20,100 20,30 #2f6fb5 3 ; o 60 30 13 #f4d35e ; o 110 30 13 #f4d35e ; - 200,20 320,20 320,110 200,110 200,20 #178a4b 3 ; - 200,65 320,65 #178a4b 3 ; o 260 20 13 #f4d35e ; o 260 65 13 #f4d35e ; t 85 122 "serie" 13 ; t 260 126 "parallel" 13 | De bron zit steeds in de onderste draad

## Rekenen

::: Serie
? Weerstanden van 20 Ω en 40 Ω staan in serie op 12 V. Hoe groot is de stroom?
R = 20 + 40 = 60
I = 12 : 60 = 0,2
= 0,2 A.
:::

::: Parallel
? Dezelfde weerstanden staan nu parallel op 12 V. Hoeveel stroom levert de bron?
Tak 1: 12 : 20 = 0,6
Tak 2: 12 : 40 = 0,3
0,6 + 0,3 = 0,9
= 0,9 A. Er zijn twee wegen, dus gaat er meer stroom.
:::

Zet milliampère altijd eerst om: 250 mA = 0,25 A.

## Vermogen en je energierekening

P = U × I. En de energie die je betaalt: E = P × t, in **kWh**.

::: De gameavond
? Een spelcomputer gebruikt 200 W. Je speelt 3 uur. Stroom kost € 0,30 per kWh. Wat kost dat?
0,2 × 3 = 0,6 kWh
0,6 × 0,30 = 0,18
= 18 cent.
:::

## Veilig in huis

De **groepenkast** heeft drie beveiligingen.

- Een **zekering** slaat af bij te veel stroom, meestal bij 16 A. Dat is op één groep 230 × 16 = 3680 W. Waterkoker en wasmachine tegelijk kan dus te veel zijn.
- Een **aardlekschakelaar** vergelijkt de stroom heen en terug. Ontbreekt er meer dan 30 mA, dan lekt er stroom weg, misschien door iemand heen. Hij schakelt meteen uit.
- De **aarddraad** voert lekstroom van een metalen kast af naar de grond.

## Meten zonder rookwolk

De ampèremeter hoort **in** de kring, de voltmeter **ernaast**. Zet je een ampèremeter parallel, dan maak je kortsluiting, want hij heeft bijna geen weerstand.

## Practicum: hoe reageert een lampje?

Sluit een lampje aan op een regelbare voeding. Meet I bij 1, 2, 3, 4, 5 en 6 V en teken I tegen U. Doe hetzelfde met een weerstand. Bij de weerstand krijg je een rechte lijn door de oorsprong. Bij het lampje buigt de lijn af. Bereken R bij 1 V en bij 6 V. Wat doet de temperatuur van de gloeidraad?
