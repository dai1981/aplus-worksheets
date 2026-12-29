## Rekenregels uit één gedachte
Een logaritme is een exponent. Exponenten tel je op als je machten vermenigvuldigt. Dus tel je logaritmen op als je de getallen erin **vermenigvuldigt**. Alle regels volgen hieruit.

| Macht | Logaritme |
| aᵖ · aᵠ = aᵖ⁺ᵠ | log a + log b = log(ab) |
| aᵖ : aᵠ = aᵖ⁻ᵠ | log a − log b = log({a//b}) |
| (aᵖ)ᵠ = aᵖᵠ | q · log a = log(aᵠ) |

Voor log(a + b) bestaat geen regel. Net zomin als voor aᵖ + aᵠ.

## Gelijke grondtallen maken
Los 4ˣ = 8 op. Zowel 4 als 8 is een macht van 2: 2²ˣ = 2³, dus x = 1½. Zoek altijd eerst zo’n gezamenlijk grondtal: 9 en 27 zijn machten van 3, {1/25} is 5⁻². Pas als dat niet lukt, gebruik je een logaritme.

## Logaritmische vergelijkingen
::: Twee logaritmen
? Los op: ²log(x) + ²log(x − 2) = 3
²log(x(x − 2)) = 3, dus x² − 2x = 8
(x − 4)(x + 2) = 0
x = −2 valt af, want ²log(−2) bestaat niet.
= x = 4
:::

Schrijf het domein vooraf op: hier moet x > 2 zijn. Dan zie je zonder rekenen welke kandidaat vervalt.

## Waarom juist e?
Alle functies gˣ gaan door (0, 1), maar met een andere helling. Bij 2ˣ is die helling 0,69, bij 3ˣ ongeveer 1,10. Ertussen zit een grondtal waarbij de helling precies **1** is: e ≈ 2,718. Daardoor is eˣ zijn eigen afgeleide.

!fn -3 3 0 9 1 1 2.718^x ~x+1@-1:3 0,1 | eˣ en de raaklijn in (0, 1) met helling 1.

De natuurlijke logaritme ln x is de inverse: ln(e³) = 3 en e^(ln 5) = 5. Op de havo werk je vooral met log; e en ln horen bij vwo.

## Van grondtal wisselen
Elke logaritme kun je omzetten: ᵍlog(x) = {log x//log g}. Zo teken je ²log x op een machine die alleen log kent. Het laat ook zien dat alle logaritmische grafieken **uitrekkingen** van elkaar zijn ten opzichte van de x-as.

## Grafiek van log
De grafiek van ᵍlog x heeft een verticale asymptoot x = 0, gaat door (1, 0) en stijgt eindeloos, maar tergend langzaam. Om log x boven de 6 te krijgen, moet x groter dan een miljoen zijn. Bij g tussen 0 en 1 daalt de grafiek.

## Oude rekentechniek nabouwen
Voor de komst van rekenmachines vermenigvuldigde men met een rekenliniaal: twee latten met logaritmische schalen. Maak er zelf een van karton. Zet 1 op 0 cm, 2 op 3,01 cm, 3 op 4,77 cm en zo tot 10 op 10 cm. Schuif om 2 · 3 te vinden. Leg met een rekenregel uit waarom schuiven hier vermenigvuldigen is.
