## Sandsynlighedsfelt
Et **sandsynlighedsfelt** (U, P) består af et udfaldsrum U og en funktion P, der giver hvert udfald en sandsynlighed. Summen er 1. Er alle udfald lige sandsynlige, er feltet **symmetrisk**, og P(A) = {antal i A//antal i U}.
En terning er symmetrisk. En tegnestift er ikke. Den klassiske fejl er at gå ud fra symmetri, hvor der ikke er nogen: »Enten vinder jeg, eller også gør jeg ikke, altså 50 %.«
## Uafhængighed
A og B er **uafhængige**, når P(A ∩ B) = P(A) · P(B). Fire sejre i træk med {3/5}: ({3/5})⁴ = {81/625} ≈ 13 %.
!ptree V:3/5 T:2/5 ; V:3/5 T:2/5 ; V:3/5 T:2/5 | De to første kampe.
Trækker du uden tilbagelægning, er hændelserne *afhængige*, og nævneren falder.
## Mindst én
::: Fire lamper
? Hver går i stykker med sandsynligheden 0,1. P(mindst én)?
P(ingen) = 0,9⁴ = 0,6561
1 − 0,6561
= 0,344
:::
Læg ikke 0,1 sammen fire gange. Med elleve lamper ville du få 1,1.
## Lille risiko, mange gange
| Dage | P(mindst ét svigt) ved 5 % pr. dag |
| 1 | 5 % |
| 14 | 51 % |
| 50 | 92 % |
| 100 | 99,4 % |
»Det sker næsten aldrig« er altså en dårlig undskyldning for ikke at tage backup.
## Kombinationer
Antallet af måder at vælge r ud af n på er **K(n, r)**. K(5, 2) = 10. Pascals trekant giver dem alle. Med K(n, r) kan man bygge **binomialfordelingen**, som er et hovedemne på både B og A.
## Store tals lov
Gentager du et forsøg mange gange, nærmer frekvensen sig sandsynligheden. Men *afvigelsen i antal* kan godt vokse. Efter 10.000 kast med en mønt er det helt almindeligt at have 50 plat for meget, selv om andelen er 50,5 %. Naturen retter ikke op på gamle kast; den drukner dem bare i nye.
## Et klassisk spil
Tre døre, én bil, to geder. Du vælger dør 1. Værten, som *ved*, hvor bilen er, åbner en anden dør med en ged. Skal du skifte? Ja: Så vinder du i {2/3} af tilfældene. Prøv med tre kort og en makker tyve gange, før du protesterer. Hvad ændrer sig, hvis værten *ikke* ved, hvor bilen er?
