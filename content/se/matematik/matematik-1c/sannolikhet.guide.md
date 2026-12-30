## Beroende eller inte
Oberoende betyder att den ena händelsen inte **ändrar sannolikheten** för den andra. Multiplikationen P(A) · P(B) gäller bara då. Annars används sannolikheten för B **när A redan har hänt**.
|Försök|Beroende?|
|två tärningar|nej|
|två kort utan återläggning|ja|
|syskons ögonfärg|ja|
|två lotter i en liten tombola|ja|
## Komplementet är huvudverktyget
”Minst en” på många försök har massor av grenar. ”Ingen” har en enda. P(minst en sexa på 10 kast) = 1 − ({5/6})¹⁰ ≈ 0,84.
## Upprepad risk
1 % risk per dag. På 30 dagar: 1 − 0,99³⁰ ≈ 26 %. På ett år: ungefär 97 %. Små risker som upprepas blir stora. Tvärtom: en låsning som glöms en gång på tusen händer nästan säkert någon gång under tio år.
::: Så många försök krävs
? Hur många tärningskast krävs för minst 95 % chans att få en sexa?
({5/6})ⁿ ≤ 0,05
Prova: n = 16 ger 0,054 och n = 17 ger 0,045
= 17 kast
:::
## Träd med tre steg
Fyra av tio lampor är trasiga. Du tar tre. P(alla hela) = {6/10} · {5/9} · {4/8} = {1/6}. P(exakt en trasig): tre vägar, vardera {4/10} · {6/9} · {5/8} = {1/6}, tillsammans {1/2}. Alla vägar med samma innehåll har samma sannolikhet, bara i olika ordning.
## Test och basfrekvens
Ett test hittar 95 % av de sjuka men ger också utslag för 5 % av de friska. En av hundra är sjuk. Av 10 000 personer är 100 sjuka (95 utslag) och 9 900 friska (495 utslag). Bara 95 av 590, ungefär 16 %, av dem med utslag är sjuka. Därför görs alltid ett andra test.
## Tre dörrar
Bakom en av tre dörrar finns en vinst. Du väljer en. Spelledaren, som vet, öppnar en tom. Ska du byta? Spela trettio omgångar med kort och en kamrat, femton med byte och femton utan. Förklara resultatet med ett träd. (Bytet vinner i två fall av tre.)
