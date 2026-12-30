## Tretrinsreglen
Det danske standardbevis har tre trin, og de er ens hver gang:
1. Opstil **differenskvotienten** {(f(x₀ + h) − f(x₀))//h}.
2. Reducer, til h i nævneren er væk.
3. Lad h → 0. Resultatet er **differentialkvotienten** f′(x₀).
::: f(x) = x²
? f′(x₀)
{((x₀ + h)² − x₀²)//h}
{(2x₀h + h²)//h} = 2x₀ + h
h → 0
= 2x₀ ∎
:::
## Sekant bliver til tangent
!fn -1 5 -4 16 1 4 x^2 ~5*x-4@0:4.2 6*x-9@0.9:4.1 3,9 2,4 | Fra punktet (3, 9): Den stiplede sekant har hældningen 5. Tangenten har hældningen 6.
| h | Sekantens hældning i x₀ = 4 |
| 1 | 9 |
| 0,1 | 8,1 |
| 0,01 | 8,01 |
| → 0 | 8 |
## Hvorfor ikke bare sætte h = 0?
Så står der {0/0}. Trin 2 er netop det, der gør trin 3 lovligt. Den, der springer reduktionen over, har ikke et bevis.
## Fortolkning
f′(x₀) er **væksthastigheden**. V(t) er liter efter t minutter, og V′(12) = 18 betyder: *Efter 12 minutter* vokser vandmængden med 18 liter *pr. minut*. Tid, ændring, enhed: tre ting, tre point. Enheden er altid y-enhed delt med x-enhed.
## Ikke alle kan differentieres
|x| har et knæk i 0. Fra venstre er hældningen −1, fra højre 1. Grænseværdien findes ikke, og derfor findes f′(0) heller ikke. Funktionen er kontinuert der, men ikke **differentiabel**.
## Momentanfart
Kører du 60 km på en time, er *gennemsnitsfarten* 60 km/t. Speedometeret viser noget andet: farten lige nu. Den kan man ikke måle på nul sekunder, for på nul sekunder kører man nul meter. Løsningen er at måle på kortere og kortere tid og se, hvad tallet nærmer sig. Det er hele ideen bag f′. Newton opfandt den for at beskrive planeterne, og Leibniz fandt den samtidig på en anden måde. De skændtes om æren resten af livet.
## Notation
f′(x), y′ og {dy/dx} betyder det samme. Den sidste minder om, at det hele begyndte som en brøk.
## Konstant og linje
Vis selv, at f(x) = k giver f′(x) = 0, og at f(x) = ax + b giver f′(x) = a. I begge tilfælde forsvinder h, allerede før du lader det gå mod 0. Prøv derefter med {1/x}. Der skal du sætte på fælles brøkstreg i trin 2.
