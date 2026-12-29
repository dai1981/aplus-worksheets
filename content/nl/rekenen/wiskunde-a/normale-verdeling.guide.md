## Waarom die klok overal opduikt
De lengte van een mens hangt af van honderden kleine invloeden: genen, voeding, slaap. Tel je veel kleine toevalligheden op, dan ontstaat vanzelf een klokvorm. Lengtes, meetfouten en vulgewichten zijn daarom vaak ongeveer **normaal verdeeld**. Inkomens en wachttijden meestal niet.

!bell 180 7 173:187 | Tussen μ − σ en μ + σ ligt ongeveer 68%.

## Altijd eerst tekenen
Schets de klok, zet μ in het midden, kleur het stuk dat gevraagd wordt en schat het percentage. Met de vuistregels heb je al veel antwoorden zonder rekenmachine.

| Gebied | Aandeel |
| boven μ | 50% |
| boven μ + σ | 16% |
| boven μ + 2σ | 2,5% |
| tussen μ en μ + σ | 34% |

## Kans, grens, μ of σ
Er zijn vier soorten vragen. Is de **grens** bekend, dan bereken je een kans met normalcdf. Is de **kans** bekend, dan zoek je de grens met invNorm. Ontbreekt μ of σ, dan werk je met een vergelijking of een tabel op je rekenmachine.

::: Vulmachine
? Pakken suiker wegen gemiddeld 1005 g met σ = 4 g. Hoeveel procent weegt minder dan 1000 g? En welk gewicht wordt door 1% van de pakken niet gehaald?
P(X < 1000) = normalcdf(−10⁹⁹, 1000, 1005, 4) ≈ 0,106
invNorm(0,01; 1005; 4) ≈ 995,7
= 10,6%, en 995,7 gram
:::

invNorm werkt met de oppervlakte **links** van de grens. Vraagt men de 5% zwaarste, vul dan 0,95 in.

## Eerlijk vergelijken met z
Je haalde een 7,5 voor biologie (μ = 6,5, σ = 0,8) en een 7,8 voor Engels (μ = 7,2, σ = 1,2). Relatief? z = 1,25 tegenover z = 0,5. Voor biologie lag je veel verder boven de groep.

## De wortel-n-wet
Neem je het gemiddelde van n pakken, dan is de spreiding daarvan kleiner: σ : √n. Bij 16 pakken wordt 4 g dus 1 g. Het is veel minder waarschijnlijk dat zestien pakken **gemiddeld** te licht zijn dan dat één pak te licht is. Let op of een vraag over één exemplaar of over een steekproef gaat.

## Van stappen naar vloeiend
Een normale verdeling is continu: de kans op precies 180,000 cm is 0. Je vraagt altijd naar een gebied. Of je < of ≤ schrijft, maakt dus niet uit. Bij de binomiale verdeling maakt dat juist wel uit!

## Praktisch: normaal of niet?
Weeg veertig snoepjes, bonen of muntjes op een precieze weegschaal, of meet veertig handspannes. Maak een histogram en bereken gemiddelde en standaardafwijking. Controleer hoeveel procent binnen één en binnen twee standaardafwijkingen ligt. Ligt dat in de buurt van 68 en 95? Bespreek waar je metingen van de klok afwijken en waarom.
