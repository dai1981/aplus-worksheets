## Produktregeln i en rektangel
En rektangel har sidorna f och g. När x ökar växer båda. Den nya arean är en remsa f′ · g längs ena sidan, en remsa f · g′ längs den andra och ett försumbart litet hörn.

**(fg)′ = f′g + fg′**

!mul f df / g dg / fg g·df f·dg litet | De två remsorna är de två termerna i regeln. Hörnet går mot noll fortare än de andra.
## Kvotregeln följer
Skriv q = {f/g}, alltså f = qg. Derivera: f′ = q′g + qg′. Lös ut q′ = {f′ − qg′//g} = {f′g − fg′//g²}. Ordningen i täljaren spelar roll på grund av minustecknet.
|Funktion|Derivata|
|x² · eˣ|(2x + x²)eˣ|
|x ln x|ln x + 1|
|{x//x + 1}|{1//(x + 1)²}|
|tan x|1 + tan²x|
|{ln x//x}|{1 − ln x//x²}|
## Behövs regeln?
{x³ + 2x//x} förkortas. {5//x²} är 5x⁻². {sin x//4} är en konstant gånger sin x. Kvotregeln på dessa blir rätt men onödigt lång.
## Bryt ut innan du löser
f(x) = x²e⁻ˣ. f′(x) = 2xe⁻ˣ − x²e⁻ˣ = xe⁻ˣ(2 − x). Eftersom e⁻ˣ aldrig är noll är nollställena 0 och 2. Outvecklat hade ekvationen varit hopplös.

!fn -1 8 0 3 1 1 x*x*exp(-x) .,0,0 .,2,0.541 | Minimum i origo och maximum i x = 2.
::: Tillsammans med kedjeregeln
? Derivera f(x) = x · sin 3x och bestäm f′(π).
f′(x) = sin 3x + 3x cos 3x
f′(π) = 0 + 3π · (−1)
= −3π
:::
## tan x på två sätt
{sin x//cos x} ger {cos²x + sin²x//cos²x} = {1//cos²x}. Dela i stället termvis: 1 + tan²x. Samma sak. Vilken form passar bäst beror på nästa steg.
## Medicin i blodet
Koncentrationen är c(t) = 6t · e^(−0,5t) mg/l, t i timmar. När är den som högst och hur hög är den? När **minskar** den snabbast? Den sista frågan kräver andraderivatan. Rita och kontrollera. Hur ändras svaren om 0,5 byts mot 0,25?
## Tre faktorer
(fgh)′ = f′gh + fg′h + fgh′. En faktor i taget deriveras, resten står kvar. Pröva på x · x · x: tre likadana termer x² ger 3x². Regeln stämmer alltså med potensregeln, precis som den ska.
