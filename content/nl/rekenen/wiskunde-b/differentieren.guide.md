## Eerst uitkleden, dan differentiëren
De regels zijn niet moeilijk; het herkennen wel. Vraag je bij elke functie af: wat is de **laatste** bewerking als ik er een getal in stop?

| Laatste | Regel | Voorbeeld |
| optellen | term voor term | x³ + 5x |
| vermenigvuldigen | productregel | x² · eˣ |
| delen | quotiëntregel | {x//x + 1} |
| functie van iets | kettingregel | (3x + 1)⁵ |

## Schrijf alles als macht
{6//x²} = 6x⁻², dus de afgeleide is −12x⁻³ = −{12//x³}. En x√x = x^(1½) geeft 1½ · x^(½) = 1½√x. Wie de breuk of wortel laat staan, gebruikt al snel een regel die niet bestaat.

## Kettingregel: van buiten naar binnen
::: Laag voor laag
? Differentieer f(x) = √(x² + 9)
Buitenste laag: √u, afgeleide {1//2√u}
Binnenste laag: u = x² + 9, afgeleide 2x
f′(x) = {1//2√(x² + 9)} · 2x
= {x//√(x² + 9)}
:::

Het vergeten van de factor 2x heet niet voor niets “de ketting breekt”. Controlevraag: heb ik de afgeleide van de binnenkant ergens staan?

## Product en quotiënt
De productregel is netjes symmetrisch: f′g + fg′. De quotiëntregel niet: {f′g − fg′//g²}. Een ezelsbruggetje: *nat min tan gedeeld door noemer kwadraat*, noemer keer afgeleide teller min teller keer afgeleide noemer. Werk de teller uit, maar laat de noemer als kwadraat staan.

Soms kun je de quotiëntregel vermijden: {x² + 3x//x} = x + 3.

## Bijzondere functies
(eˣ)′ = eˣ, (2ˣ)′ = 2ˣ · ln 2 en (ln x)′ = {1//x}. Bij e^(3x) komt er door de ketting een 3 voor. Bij ln(5x) gebeurt er iets grappigs: {1//5x} · 5 = {1//x}. Logisch, want ln(5x) = ln 5 + ln x, en ln 5 is een constante.

## De afgeleide klopt met het plaatje
!fn -3 3 -6 6 1 2 x^3-3*x ~3*x^2-3 -1,2 1,-2 | De stippellijn is de afgeleide: nul waar de grafiek een top heeft.

Is f stijgend, dan ligt f′ boven de x-as. Met die blik ontdek je tekenfouten zonder te rekenen.

## Numeriek nakijken
Bereken met je machine {f(2,001) − f(2)//0,001}. Komt dat bijna overeen met jouw f′(2), dan is de afgeleide vrijwel zeker goed. Kost een halve minuut.

## Maak een kaartspel
Schrijf twintig functies op kaartjes en op twintig andere hun afgeleiden. Zorg dat er vijf dubbelgangers tussen zitten, zoals (2x + 1)³ met afgeleide 3(2x + 1)² én 6(2x + 1)². Speel memory of bingo. Leg bij elke foute kaart uit welke regel iemand vergat. Welke fout komt in jouw groepje het vaakst voor?
