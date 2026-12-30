## Omdrejningslegemer
Drej grafen for f om x-aksen. Skær legemet i tynde skiver. Hver skive er en cylinder med radius f(x) og tykkelse dx, altså rumfang π · f(x)² · dx. Læg dem sammen: **V = π ∫ f(x)² dx** fra a til b.
::: En kegle
? y = x fra 0 til 3
V = π ∫ x² dx = π · {27/3}
= 9π ≈ 28,3
:::
!solids cone sphere cylinder | y = x giver en kegle, en halvcirkel giver en kugle, og en vandret linje giver en cylinder.
Kvadrér *før* du integrerer. (∫ f)² er noget helt andet.
## Bevis kuglens rumfang
Halvcirklen y = √(r² − x²) fra −r til r. y² = r² − x². Stamfunktionen er r²x − {x³//3}. Indsat: 2(r³ − {r³//3}) = {4/3}r³. Gang med π: **V = {4/3}πr³**. ∎ Formlen fra 9. klasse, endelig bevist. Det er et af de smukkeste eksamensspørgsmål.
## Areal mellem kurver
::: Parabel og linje
? y = 4x og y = x²
Skæring: x = 0 og x = 4
∫ (4x − x²) dx = 32 − {64/3}
= {32/3} ≈ 10,7
:::
!fn -1 5 -2 18 1 2 4*x x^2 0,0 4,16 | Arealet ligger mellem linjen (øverst) og parablen.
## Integration ved substitution
∫ 2x · e^(x²) dx: Sæt t = x². Så er dt = 2x dx, og integralet bliver ∫ eᵗ dt = eᵗ + k = e^(x²) + k. Metoden er *kædereglen baglæns*. Kig efter en faktor, der er den indre funktions afledede.
| f(x) | F(x) |
| cos(kx) | {1/k} sin(kx) |
| sin(kx) | −{1/k} cos(kx) |
| {1/x} | ln(x), x > 0 |
## Middelværdi
Gennemsnittet af f på [a; b] er {1//(b − a)} ∫ f(x) dx. For 4x² på [0; 2] er det {1/2} · {32/3} = {16/3}. Tænk på middeltemperaturen over et døgn.
## Enheder
Et areal på papiret måles i enheder gange enheder. Er x i timer og f i kW, bliver arealet kWh.
## Design en vase
Mål en vases radius for hver anden centimeter, lav en polynomiel regression, og regn rumfanget. Fyld bagefter vasen med vand, og mål. Hvor tæt kom du? Indersiden er mindre end ydersiden. Det er en ægte modelleringsopgave.
