## En funktionsundersøgelse
Punkterne skal du kunne på rad: definitionsmængde, nulpunkter, fortegn, monotoni, ekstrema, asymptoter, værdimængde, graf.
::: Asymptoter
? f(x) = {(2x + 1)//(x − 3)}
Nævneren er 0 i x = 3, tælleren er 7
For store x: {(2 + 1/x)//(1 − 3/x)} går mod 2
= lodret x = 3, vandret y = 2
:::
!fn -6 12 -8 12 2 4 (2*x+1)/(x-3)@-6:2.4 (2*x+1)/(x-3)@3.6:12 ~2 | De to grene nærmer sig y = 2 langt ude og løber op og ned ad x = 3.
## Lodret kræver to ting
Nævneren skal gå mod 0, og tælleren må *ikke*. Er begge 0, skal du forkorte først, for måske er der bare et hul.
## Vandret: sammenlign graderne
| Grad i tæller | Asymptote |
| mindre end nævnerens | y = 0 |
| lig med | forholdet mellem koefficienterne |
| én større | skrå |
y = −4x + 3 + {9//(x − 1)}: Brøken dør ud, og y = −4x + 3 er den **skrå asymptote**. Læreplanen kræver ikke skrå asymptoter, men de er lette at se.
## Krumning og vendepunkt
f″ > 0: Grafen krummer opad som en skål. f″ < 0: som en paraply. Skifter f″ fortegn, er der et **vendepunkt**. I smittekurven er det dagen, hvor væksten er *størst* og begynder at bremse. x⁴ har f″(0) = 0, men intet vendepunkt, for fortegnet skifter ikke.
## Logistisk vækst
f(x) = {500//(1 + 49e^(−0,8x))} har to vandrette asymptoter: y = 0 og y = 500. Vendepunktet ligger ved y = 250, *halvvejs*. Harer på en ø, smitte i en by og salget af elcykler følger ofte den form.
## Værdimængden kommer til sidst
Når monotoni og asymptoter er på plads, kan du *aflæse* Vm. For eksemplet ovenfor er det alle tal undtagen 2: Kurven kommer vilkårligt tæt på, men {(2x + 1)//(x − 3)} = 2 ville kræve, at 1 = −6. Umuligt.
## Skitsér før CAS
Tegn asymptoterne stiplet først, så nulpunkterne, så et par punkter. Resten giver sig selv. Tegn derefter i programmet, og se, om vinduet skjuler noget. Et for lille vindue er den mest almindelige grund til forkerte konklusioner.
