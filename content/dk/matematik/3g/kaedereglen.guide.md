## Løgreglen
En **sammensat funktion** f(g(x)) har lag. Differentiér den ydre med den indre *uændret* indeni, og gang med den indre afledede: **f(g(x))′ = f′(g(x)) · g′(x)**.
::: Potens af en parentes
? (3x − 1)⁴
Ydre: 4( · )³. Indre: 3
4(3x − 1)³ · 3
= 12(3x − 1)³
:::
| Funktion | Afledet |
| e^(kx) | k · e^(kx) |
| ln(2x + 1) | {2//(2x + 1)} |
| sin(4x) | 4 cos(4x) |
| √(x² + 1) | {x//√(x² + 1)} |
## Hvorfor gange?
Drejer hjul B dobbelt så hurtigt som A, og C tre gange så hurtigt som B, drejer C *seks* gange så hurtigt som A. Hastigheder i kæde ganges. {dy/dx} = {dy/du} · {du/dx} ser ud, som om du forkortes væk.
!flow x ; x²_+_1 ; √(x²_+_1) | Først ind i den indre funktion, så ind i den ydre.
## Find lagene
Spørg: Hvis jeg skulle regne f(2) på lommeregneren, hvad ville jeg så taste *til sidst*? Det er den yderste. Ved e^(x² − 7) er det e, og den afledede er 2x · e^(x² − 7).
## Tre lag
sin²(3x) er (sin(3x))². Yderst et kvadrat, så sinus, så 3x: 2 sin(3x) · cos(3x) · 3 = 6 sin(3x) cos(3x), som også er 3 sin(6x).
## Uden kædereglen
(3x − 1)² kan ganges ud: 9x² − 6x + 1 med den afledede 18x − 6. Kædereglen giver 2(3x − 1) · 3 = 18x − 6. Samme svar. Gør det én gang, så tror du på reglen.
## Skriv lagene ned
Lav to små linjer ved siden af opgaven: »ydre: … indre: …«, og skriv begge afledede under. Først derefter samler du svaret. Metoden virker langsom de første ti gange og fejlfri resten af året. De fleste tabte point skyldes, at den indre afledede blev glemt, ikke at den var svær.
## Tal på prøve
f(x) = (3x + 2)⁴ har f′(0) = 4 · 2³ · 3 = 96. Regn (3 · 0,001 + 2)⁴ på lommeregneren, træk 16 fra, og del med 0,001. Du får cirka 96,2. Tæt på, og kun fordi h ikke er nul. Den test virker på enhver afledet, du er usikker på.
## Olie på havet
En cirkelrund oliepøl vokser. Radius øges med 2 m pr. time. Hvor hurtigt vokser arealet, når r = 50 m? A = πr², A′ = 2πr · r′ = 2π · 50 · 2 ≈ 628 m² pr. time. Opgaven hedder *koblede væksthastigheder*, og kædereglen er hele løsningen.
