## Skiver som stables
Skjær et brød i tynne skiver. Volumet er summen av skivenes areal ganger tykkelse. I grensen: V = ∫ₐᵇ A(x) dx, der A(x) er arealet av tverrsnittet.
Roterer grafen om x-aksen, er hvert tverrsnitt en sirkel med radius f(x): **V = π∫ₐᵇ f(x)² dx**.
Kvadrer *før* du integrerer. π(∫f)² er noe helt annet.
## Bevis kuleformelen
!fn -3.5 3.5 -0.5 3.5 1 1 (9-x^2)^0.5@-3:3 | Halvsirkelen y = √(9 − x²) roteres om x-aksen og blir en kule.
::: Kulas volum
? Rotér y = √(r² − x²) fra −r til r.
V = π∫(r² − x²) dx
Antiderivert: r²x − {x³//3}
I r: {2r³//3}. I −r: −{2r³//3}
= V = {4/3}πr³
:::
Formelen du lærte på 10. trinn er ikke lenger et tall å huske, men noe du kan vise.
## Hulrom
Området mellom to grafer rotert gir en ring: V = π∫(ytre² − indre²) dx. *Ikke* (ytre − indre)².
Mellom y = x og y = x² fra 0 til 1: π({1/3} − {1/5}) = {2π//15}.
## Trigonometriske og eksponentielle
| f(x) | Antiderivert |
| cos kx | {sin kx//k} |
| sin kx | −{cos kx//k} |
| e^(kx) | {e^(kx)//k} |
| {1/x} | ln &#124;x&#124; |
For sin²x bruker du sin²x = {1 − cos 2x//2}. En bølge av sinus rotert om x-aksen har volumet {π²//2}.
## Uendelig lang, men endelig
Rotér y = {1/x} fra 1 til uendelig. Volumet er π∫x⁻² dx = π. Overflata er uendelig! Du kan fylle trompeten med maling, men ikke male den. Legg merke til hva som skjuler seg i ordet «maling».
## Sett grensene riktig
Skal du finne arealet mellom to grafer, er grensene skjæringspunktene. Krysser grafene midt i området, bytter de plass om å ligge øverst, og du må dele integralet i to. Tegn alltid først. Et volum eller areal som blir negativt, forteller at rekkefølgen er feil.
## Mål et egg eller en vase
Ta bilde av et egg, legg konturen inn i GeoGebra, og tilpass en funksjon til øvre halvdel. Regn ut volumet. Kontroller ved å senke egget i vann og måle hvor mye som renner over. Prøv flere funksjonstyper. Hvilken gir minst avvik med færrest parametre?
