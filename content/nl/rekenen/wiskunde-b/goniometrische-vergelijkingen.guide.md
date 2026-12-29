## Hoe vaak komt de lift langs?
Een punt op een draaiend wiel bereikt halve hoogte twee keer per ronde: één keer omhoog, één keer omlaag. En dat bij **elke** ronde opnieuw. Vandaar dat zulke vergelijkingen oneindig veel oplossingen hebben, tenzij de opgave een interval geeft.

!fn 0 2*pi -1 1 pi/2 0.5 sin(x) 0.5 | De lijn y = ½ snijdt de golf twee keer per periode.

## Van de cirkel naar de regels
| Vergelijking | Oplossingen |
| sin A = sin B | A = B + 2kπ of A = π − B + 2kπ |
| cos A = cos B | A = B + 2kπ of A = −B + 2kπ |
| tan A = tan B | A = B + kπ |

Bij sinus is er symmetrie in de y-as van de eenheidscirkel (gelijke hoogte), bij cosinus in de x-as. Teken een cirkeltje in de kantlijn als je de regel vergeet.

## Eerst k erbij, dan pas delen
::: Dubbele hoek
? Los exact op voor x in [0, 2π]: sin(2x) = ½
2x = {π//6} + 2kπ of 2x = {5π//6} + 2kπ
x = {π//12} + kπ of x = {5π//12} + kπ
k = 0 en k = 1 invullen
= {π//12}, {5π//12}, {13π//12} en {17π//12}
:::

De meeste gemiste punten: iemand schrijft de + 2kπ pas **na** het delen op. Dan verlies je de helft van de oplossingen.

## Gelijke vormen maken
Staat er sin A = cos B? Maak er twee sinussen van met cos B = sin(B + {π//2}). Staat er 2sin²x + sin x = 0? Haal sin x buiten haakjes: sin x = 0 of sin x = −½. Staan er sin²x en cos x samen, vervang dan sin²x door 1 − cos²x.

## Hoeveel antwoorden verwacht je?
sin(3x) = 0,2 op [0, 2π] heeft 3 periodes, dus 6 oplossingen. Reken dit vooraf uit. Bij waarden 1 en −1 is er maar één per periode, en bij 1,2 geen enkele: buiten [−1, 1] bestaat er niets.

## Exact of met de rekenmachine
Zie je 0, ½, ½√2, ½√3 of 1, dan hoort er een mooie hoek bij en is exact oplossen de bedoeling. Bij 0,3 gebruik je sin⁻¹. Die geeft maar **één** hoek; de tweede haal je zelf uit de symmetrie: π − 0,305 ≈ 2,837.

## Controleren
Teken beide kanten in je rekenmachine op het gegeven interval. Klopt het aantal snijpunten? Zo nee, dan ben je een familie oplossingen vergeten of heb je er een meegenomen die buiten het interval ligt. Kijk ook of de randen meedoen.

## Haven open of dicht?
Een schip heeft minstens 1,2 m water boven het gemiddelde nodig om binnen te lopen. Gebruik voor de waterhoogte h = 1,9 · cos({2π//12,4} · t) met t in uren na hoogwater. Bereken alle tijdvakken in één etmaal waarin het kan. Zoek daarna echte getijgegevens van Rijkswaterstaat en onderzoek hoe goed een zuivere cosinus past. Wat doet springtij met jouw antwoord?
