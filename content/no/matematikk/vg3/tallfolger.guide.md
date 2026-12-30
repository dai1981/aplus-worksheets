## To måter å beskrive samme følge
**Rekursivt**: aₙ₊₁ = aₙ + 4, a₁ = 3. **Eksplisitt**: aₙ = 4n − 1. Den første er lett å programmere, den andre lett å hoppe i.
| | Aritmetisk | Geometrisk |
| fast | differanse d | kvotient k |
| ledd n | a₁ + (n − 1)d | a₁ · kⁿ⁻¹ |
| sum | {n(a₁ + aₙ)//2} | a₁ · {kⁿ − 1//k − 1} |
Eksponenten er n − 1, for det er bare n − 1 *skritt* fra første til n-te ledd.
## Hvorfor virker sumformlene?
Aritmetisk: Skriv rekka forlengs og baklengs, og legg sammen. Alle parene er like.
Geometrisk: Skriv S og k · S under hverandre, og trekk fra. Nesten alt forsvinner, og bare a₁kⁿ − a₁ står igjen.
## Uendelige rekker
Er |k| < 1, nærmer kⁿ seg null, og summen blir {a₁//1 − k}. {1/2} + {1/4} + {1/8} + … = 1.
!graph 25 100 1:50 2:75 3:87.5 4:93.75 5:96.875 | Delsummene i prosent av 1. De kryper mot 100.
At leddene går mot null, er *nødvendig*, men ikke nok: 1 + {1/2} + {1/3} + {1/4} + … vokser over alle grenser.
::: Annuitetslån
? Lån 1 000 000 kr til 5 % i 20 år. Hva blir årlig beløp x?
Nåverdien av betalingene er en geometrisk rekke
1 000 000 = x · {1 − 1,05⁻²⁰//0,05}
1 000 000 ≈ x · 12,462
= Omtrent 80 240 kr
:::
## Konvergensområde
1 + (x − 2) + (x − 2)² + … har k = x − 2. Rekka konvergerer når −1 < x − 2 < 1, altså 1 < x < 3, og summen er {1//3 − x}.
## Medisin over tid
En tablett på 200 mg hver dag, og kroppen fjerner 40 % per døgn. Rett etter tablett n er mengden 200 · {1 − 0,6ⁿ//0,4}, som nærmer seg 500 mg.
## Følger med overraskelser
Undersøk med program: aₙ₊₁ = {1/2}(aₙ + {2//aₙ}), Fibonaccitallenes kvotienter, og følgen «halver partall, tredoble og legg til 1 for oddetall». Hvilke konvergerer, og mot hva? Én av dem er et uløst problem. Finn ut hvilken, og hvor langt den er testet.
