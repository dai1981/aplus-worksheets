## Beviset, som alle skal kunne
**Sætning.** Går grafen for f(x) = ax + b gennem (x₁, y₁) og (x₂, y₂), er a = {(y₂ − y₁)//(x₂ − x₁)}.
**Bevis.** Punkterne ligger på grafen: y₂ = ax₂ + b og y₁ = ax₁ + b. Træk dem fra hinanden: y₂ − y₁ = ax₂ − ax₁. b går ud. Sæt a uden for parentes: y₂ − y₁ = a(x₂ − x₁). Divider med x₂ − x₁, som ikke er 0, da punkterne har forskellige x-værdier. ∎
Kan du forklare, *hvorfor* man må dividere, har du svaret på det spørgsmål, der næsten altid kommer.
## Hvad a og b fortæller
Når x vokser med 1, vokser y med a. f(x + 1) − f(x) = a(x + 1) + b − ax − b = a. b er f(0).
!fn -1 6 -6 13 1 2 3*x-5 2,1 4,7 | y = 3x − 5 gennem (2, 1) og (4, 7).
::: Fra to punkter
? (2, 1) og (4, 7)
a = {6/2} = 3
b = 1 − 3 · 2 = −5
= y = 3x − 5
:::
## Skæring og ortogonalitet
To linjer skærer, hvor ax + b = cx + d. De er **parallelle**, når hældningerne er ens, og **ortogonale** (vinkelrette), når produktet af hældningerne er −1. Hældningerne 3 og −{1/3} passer sammen. Tegn en trekant på 1 og 3 og drej den 90°, så ser du hvorfor.
## Hældningsvinklen
tan(v) = a. En vej med 12 % stigning har a = 0,12 og v ≈ 6,8°. En linje med a = 1 danner 45° med x-aksen.
## Skæring med x-aksen
Sæt y = 0: 3x − 5 = 0 giver x = {5/3}. Punktet er ({5/3}, 0), ikke bare {5/3}. Til skæring med y-aksen sætter du x = 0.
## Er sammenhængen lineær?
Lav en tabel med lige store skridt i x. Er *forskellen* mellem y-værdierne den samme hver gang, er svaret ja.
## Lineær regression i praksis
Data ligger aldrig helt på en linje. Regressionen vælger den linje, hvor summen af de kvadrerede afvigelser er mindst. Skriv altid: hvad x og y er, den fundne model, hvad a betyder *i sammenhængen*, og i hvilket interval modellen er rimelig. »Prisen stiger med 14 kr. pr. km« er en fortolkning. »a er 14« er det ikke.
