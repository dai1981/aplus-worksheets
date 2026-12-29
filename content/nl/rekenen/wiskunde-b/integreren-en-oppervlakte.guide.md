## Oppervlakte onder een snelheidsgrafiek
Rijd je twee uur lang 80 km per uur, dan is de afstand 160 km: de oppervlakte van een rechthoek onder de snelheidslijn. Verandert je snelheid voortdurend, dan snijd je het gebied in dunne strookjes en tel je op. Maak je de strookjes oneindig dun, dan krijg je een **integraal**. Dit onderwerp hoort bij wiskunde B op het vwo.

!fn 0 4 0 10 1 2 -1*(x-1)^2+9 1,9 4,0 | Hoeveel ligt er onder deze boog? Met rechthoekjes kun je het schatten, met een primitieve weet je het precies.

## Primitiveren: de afgeleide achteruit
Je zoekt een functie waarvan f de afgeleide is. Differentieer je antwoord **altijd** ter controle.

| f(x) | F(x) |
| xⁿ (n niet −1) | {xⁿ⁺¹//n + 1} |
| {1//x} | ln x (voor x > 0) |
| eˣ | eˣ |
| cos x | sin x |
| (ax + b)ⁿ | {(ax + b)ⁿ⁺¹//a(n + 1)} |

Bij de laatste rij **deel** je door de a van de binnenkant. Bij differentiëren vermenigvuldigde je ermee.

## Waarom + c?
x², x² + 5 en x² − 100 hebben dezelfde afgeleide. Een primitieve ligt dus pas vast als je één punt weet. Bij een bepaalde integraal valt c weg, want hij staat in F(b) én in F(a).

## Een berekening opschrijven
::: Tussen lijn en parabool
? Bereken de oppervlakte tussen y = x + 2 en y = x².
Snijpunten: x² − x − 2 = 0, dus x = −1 en x = 2.
Boven min onder: x + 2 − x²
Primitieve: ½x² + 2x − ⅓x³
F(2) = {10/3} en F(−1) = −{7/6}
= {27/6} = 4½
:::

Neem altijd **bovenste min onderste** grafiek. Dan maakt het niet uit of een deel onder de x-as ligt.

## Onder de as telt negatief
De integraal van sin x van 0 tot 2π is 0, want berg en dal heffen elkaar op. De oppervlakte is 4. Splits bij de nulpunten en neem van elk deel de absolute waarde.

!fn 0 2*pi -1 1 pi/2 1 sin(x) | Berg en dal zijn even groot: samen 4, maar als integraal 0.

## Omwentelingslichamen
Draai een grafiek om de x-as en je krijgt een vaasvorm. Elk plakje is een schijf met straal f(x), dus de inhoud is π keer de integraal van (f(x))². Kwadrateer **eerst** en integreer daarna. Draai je y = √x op [0, 4], dan krijg je π · [½x²] = 8π.

## Meet een echt glas
Zet een wijnglas naast een liniaal en maak een foto recht van opzij. Lees op tien hoogtes de straal af. Zoek met je rekenmachine een passende functie. Bereken de inhoud met een integraal en controleer met een maatbeker. Hoeveel procent zit je ernaast, en hoe dik is het glas dat je vergat mee te rekenen?
