## Het (v,t)-diagram vertelt alles

- **Steilheid** van de lijn: versnelling.
- **Oppervlakte** onder de lijn: verplaatsing.

!trend 0 5 20 0:0 5:15 15:15 25:0 | Snelheid in m/s tegen de tijd in s

::: Lees alles af
? Bereken de versnelling in de eerste 5 s, de vertraging aan het eind en de totale afstand.
a = 15 : 5 = 3 m/s²
Vertraging: 15 : 10 = 1,5 m/s²
Afstand: 0,5 · 5 · 15 + 10 · 15 + 0,5 · 10 · 15 = 262,5
= 3 m/s², 1,5 m/s² en 263 m.
:::

Is de grafiek gebogen, dan bepaal je de versnelling op één tijdstip met de **raaklijn**. Teken hem lang: kleine afleesfouten tellen dan minder.

## Eerste wet: het evenwicht van krachten

Een parachutist valt met constante snelheid. Dan is de luchtweerstand precies even groot als de zwaartekracht. Veel leerlingen maken de zwaartekracht groter “omdat hij nog valt”. Dat klopt niet: constante snelheid betekent F_res = 0.

## Tweede wet: eerst F_res

::: De bakfiets
? Een bakfiets met lading heeft een massa van 160 kg. De voortstuwende kracht is 90 N, de tegenwerkende krachten zijn samen 26 N. Bereken de versnelling.
F_res = 90 − 26 = 64 N
a = 64 : 160 = 0,40
= 0,40 m/s².
:::

Vul nooit zomaar één kracht in bij F = m · a. Teken eerst alle krachten.

## Derde wet: twee voorwerpen

Actie en reactie werken op **verschillende** voorwerpen. Jij duwt met je voet het water naar achteren, het water duwt jou naar voren.

Zwaartekracht op een boek en de normaalkracht van de tafel vormen géén actie-reactiepaar: ze werken beide op het boek. De tegenhanger van de zwaartekracht is de kracht waarmee het boek de aarde aantrekt.

## Krachten ontbinden

!draw 340 180 ; - 30,160 310,160 #a08c78 3 ; - 30,160 310,40 #2c3a2f 4 ; r 165 70 34 24 #f6dfb4 K 2 ; > 182,88 182,155 #c23b3b ; > 172,98 118,120 #2f6fb5 ; t 200 140 "Fz" 14 ; t 104 104 "Fz,//" 13 ; t 98 153 "α" 15 | Op een helling zorgt alleen het deel langs de helling voor versnelling

F_z,// = F_z · sin α en F_z,⊥ = F_z · cos α. Controle: bij α = 0 moet het deel langs de helling nul zijn, en sin 0 = 0.

::: De helling van de brug
? Een fietser van 80 kg (met fiets) staat op een brughelling van 3,0°. Hoe groot is de component langs de helling?
F_z = 80 · 9,81 = 784,8 N
784,8 · sin 3,0° ≈ 41
= 41 N.
:::

## Moment (havo)

Bij hefbomen in evenwicht geldt F₁ · r₁ = F₂ · r₂. De arm r is de **loodrechte** afstand van het draaipunt tot de werklijn, niet zomaar de lengte van de stang.

## Significante cijfers

Is een gegeven 3,0 (twee cijfers) en een ander 9,81 (drie), dan geef je het antwoord in twee. Rond pas aan het eind af.

## Modelleren

Bouw in een rekenblad de val van een muffinvorm: v_nieuw = v + a · Δt met a = g − k · v² : m en Δt = 0,01 s. Kies k zo dat de eindsnelheid klopt met een filmpje. Stapel twee vormpjes. Hoeveel groter wordt de eindsnelheid in je model, en hoeveel in het echt?
