## Sammansatt betyder två maskiner i rad
(3x + 1)⁴: först den inre u = 3x + 1, sedan den yttre u⁴. En liten ökning av x ger tre gånger så stor ökning av u, och den i sin tur ger 4u³ gånger så stor ökning av y. Faktorerna multipliceras:

**{dy/dx} = {dy/du} · {du/dx}**, här 4(3x + 1)³ · 3 = 12(3x + 1)³.

!flow x ; inre u ; yttre y | Två förstoringar efter varandra multipliceras.
## Identifiera inre och yttre
|Funktion|Inre|Derivata|
|sin 5x|5x|5 cos 5x|
|e^(x²)|x²|2x · e^(x²)|
|ln(3x + 2)|3x + 2|{3//3x + 2}|
|√(x² + 1)|x² + 1|{x//√(x² + 1)}|
|cos³x|cos x|−3 cos²x sin x|

Fråga: vad skulle du räkna **sist** på en räknare? Det är den yttre.
## cos³x och cos x³
cos³x betyder (cos x)³, yttre är kuben. cos(x³) har yttre cosinus och derivatan −3x² sin(x³). En parentes gör hela skillnaden.
## Tre lager
sin²(4x) = (sin 4x)². Utifrån och in: 2 sin 4x · cos 4x · 4 = 8 sin 4x cos 4x, som är 4 sin 8x. Ingen faktor får glömmas, och den inre funktionen ska stå **orörd** i den yttre derivatan.
::: Oljefläcken
? Radien i en cirkulär fläck växer 0,5 m/min. Hur fort växer arean när radien är 8 m?
{dA/dt} = 2πr · {dr/dt}
2π · 8 · 0,5
≈ 25 m²/min
:::
## Baklänges
Primitiv till cos 3x är {sin 3x//3} + C. Primitiv till x · e^(x²) är {1/2}e^(x²) + C, för derivatan ger faktorn 2x. Känn igen när den inre derivatan redan finns i uttrycket. Primitiv till bara e^(x²) går däremot inte att skriva med de vanliga funktionerna.
## Kontroll i en punkt
Välj x = 0,5 och låt räknaren ta central differens på sin 5x. Stämmer värdet med 5 cos 2,5 ≈ −4,0?
## Ballongen
Blås upp en ballong med ungefär lika stora andetag. Mät omkretsen efter varje. Växer radien lika mycket varje gång? Förklara med {dV/dt} = 4πr² · {dr/dt}: vad måste hända med {dr/dt} när r blir stor?
