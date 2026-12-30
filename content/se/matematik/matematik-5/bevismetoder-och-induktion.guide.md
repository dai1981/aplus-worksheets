## Tre vägar
|Metod|Antag|Visa|
|direkt|P|Q|
|kontraposition|inte Q|inte P|
|motsägelse|P och inte Q|något omöjligt|
## Motsägelse: √2 är irrationellt
Antag √2 = {a/b}, förkortat så långt det går. Då är a² = 2b², så a² är jämnt och därmed a jämnt. Skriv a = 2c: 4c² = 2b², alltså b² = 2c², och b är också jämnt. Men då gick bråket att förkorta med 2. Omöjligt. Antagandet var fel.
## Induktion som dominobrickor
1. **Basfall:** första brickan faller. P(1) är sant.
2. **Induktionssteg:** om bricka p faller så faller p + 1.

Då faller alla. Steg 2 bevisar inte P(p). Det bevisar bara **kedjan**.
::: Summan av de n första udda talen är n²
? Bevisa att 1 + 3 + 5 + … + (2n − 1) = n².
n = 1: 1 = 1² stämmer
Antag sant för p: summan är p²
Nästa term är 2p + 1: p² + 2p + 1 = (p + 1)²
= sant för p + 1, alltså för alla n ≥ 1
:::
!rects 1x1 2x2 3x3 4x4 | Varje ny kvadrat får en vinkelremsa med 3, 5, 7 rutor. Så ser induktionssteget ut.
## Delbarhet
Visa att 4ⁿ − 1 är delbart med 3. Basfall: 3. Steg: 4^(p + 1) − 1 = 4 · 4^p − 1 = 4(4^p − 1) + 3. Första termen är delbar enligt antagandet, den andra uppenbart. Knepet är att **tvinga fram** det antagna uttrycket.
## Var basfallet behövs
Påstående: n = n + 1. Antag sant för p: p = p + 1. Lägg till ett: p + 1 = p + 2. Steget fungerar perfekt! Men ingen bricka faller, för basfallet, att 1 vore lika med 2, är falskt.
## Alla hästar har samma färg
En häst har samma färg som sig själv. Antag att varje grupp på p hästar är enfärgad. I en grupp på p + 1: ta bort den första, resten är enfärgad. Ta bort den sista, likaså. Alltså är alla lika. Var går det fel? Titta noga på steget från en häst till två. Skriv förklaringen så att en skeptisk lillebror ger med sig.
