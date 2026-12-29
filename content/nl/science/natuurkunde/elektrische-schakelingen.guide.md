## Van lading tot stroom

Stroom is lading per tijd: I = Q : t. Eén ampère is één coulomb per seconde.

::: Hoelang gaat de accu mee?
? Een telefoonaccu heeft een capaciteit van 4,5 Ah. Het toestel gebruikt gemiddeld 0,30 A. Hoelang gaat hij mee?
4,5 : 0,30 = 15
= 15 uur.
:::

Ah is een maat voor **lading**, niet voor energie. Vermenigvuldig met de spanning voor de energie in Wh.

## Een schakeling ontleden

Werk van buiten naar binnen: welke delen staan parallel, welke in serie?

!draw 340 170 ; - 40,140 40,30 #2c3a2f 3 ; - 40,30 100,30 #2c3a2f 3 ; r 100 20 44 20 #e3f1e8 K 2 ; - 144,30 200,30 #2c3a2f 3 ; - 200,30 200,55 #2c3a2f 3 ; - 160,55 280,55 #2c3a2f 3 ; - 160,55 160,65 #2c3a2f 3 ; - 280,55 280,65 #2c3a2f 3 ; r 150 65 20 40 #dceaf7 K 2 ; r 270 65 20 40 #dceaf7 K 2 ; - 160,105 160,115 #2c3a2f 3 ; - 280,105 280,115 #2c3a2f 3 ; - 160,115 280,115 #2c3a2f 3 ; - 220,115 220,140 #2c3a2f 3 ; - 220,140 40,140 #2c3a2f 3 ; t 122 56 "8,0 Ω" 13 ; t 196 88 "6,0 Ω" 13 ; t 314 88 "12 Ω" 13 ; t 110 158 "bron 12 V" 13 | Eerst het parallelle deel samennemen, dan optellen

::: Alles berekenen
? Bereken de totale weerstand, de hoofdstroom en de spanning over het parallelle deel.
1 : R = 1 : 6,0 + 1 : 12 = 0,25, dus R = 4,0 Ω
R_tot = 8,0 + 4,0 = 12 Ω
I = 12 : 12 = 1,0 A
U = 1,0 · 4,0 = 4,0 V
= 12 Ω, 1,0 A en 4,0 V.
:::

Controle: de spanning over 8,0 Ω is 8,0 V, en 8,0 + 4,0 = 12 V.

## Soortelijke weerstand

R = ρ · l : A. Een lange, dunne draad heeft een grote weerstand.

::: Verlengsnoer
? Een haspel heeft 50 m snoer met koperdraden van 1,5 mm². ρ van koper is 17 · 10⁻⁹ Ω m. Hoe groot is de weerstand van heen- en teruggaande draad samen?
l = 100 m en A = 1,5 · 10⁻⁶ m²
17 · 10⁻⁹ · 100 : 1,5 · 10⁻⁶ ≈ 1,1
= 1,1 Ω.
:::

Bij 10 A wordt er dan ruim 100 W warmte in het snoer. Rol een haspel daarom helemaal af.

Tip: 1 mm² = 10⁻⁶ m², niet 10⁻³.

## Bijzondere weerstanden

| Onderdeel | Gedrag |
| NTC | warmer: R daalt |
| PTC | warmer: R stijgt |
| LDR | meer licht: R daalt |
| diode, led | laat maar één kant door |

Gloeidraad is in feite een PTC: de (I,U)-grafiek buigt af. Een ohmse weerstand geeft een rechte lijn door de oorsprong.

## Spanningsdeler met sensor

Zet een LDR in serie met een vaste weerstand op 5 V. Wordt het donker, dan stijgt R van de LDR en krijgt die een **groter deel** van de spanning. Een elektronische schakelaar kan daarop een lantaarnpaal aanzetten. Redeneer altijd in deze volgorde: licht → R_LDR → R_tot → I → spanning over de vaste weerstand → spanning over de LDR.

## Meerdere zonnepanelen

In serie tellen de spanningen op, parallel de stromen. Staat één paneel in de schaduw van een schoorsteen, dan remt het in serie de hele rij. Een bypassdiode leidt de stroom eromheen.

## Practicum: verborgen schakeling

Een klasgenoot bouwt in een doosje een schakeling van drie gelijke weerstanden met twee uitgangen. Meet U en I en bepaal R_tot. Er zijn vier mogelijkheden voor drie weerstanden. Reken ze vooraf alle vier uit voor 100 Ω en ontmasker de schakeling zonder te openen.
