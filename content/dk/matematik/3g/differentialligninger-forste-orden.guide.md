## En ligning om vækst
I en **differentialligning** er den ubekendte en *funktion*. y′ = 3y siger: »Væksthastigheden er altid tre gange så stor som værdien.« Hvem passer til den beskrivelse? y = c · e^(3x).
| Ligning | Fuldstændig løsning |
| y′ = k | y = kx + c |
| y′ = ky | y = c · e^(kx) |
| y′ = b − ay | y = {b/a} + c · e^(−ax) |
| y′ = ay(M − y) | y = {M//(1 + c · e^(−aMx))} |
De fire typer er arvesølvet på A-niveau. Den sidste er *logistisk vækst*.
## Gør prøve
Er y = −2e^(−2x) + 3 løsning til y′ = 6 − 2y? Venstre: 4e^(−2x). Højre: 6 + 4e^(−2x) − 6 = 4e^(−2x). Ens for alle x. Altså ja.
Opgaven »undersøg, om …« løses *altid* sådan. Du behøver ikke kunne finde løsningen selv.
::: Med startbetingelse
? y′ = −3y, y(0) = 5
y = c · e^(−3x)
5 = c · e⁰ = c
= y = 5e^(−3x)
:::
!fn 0 3 0 8 0.5 1 3-2*2.718282^(-2*x) 3+4*2.718282^(-2*x) ~3 0,1 0,7 | To løsninger til y′ = 6 − 2y. Begge nærmer sig ligevægten 3, oppefra og nedefra.
## Bevis for y′ = ky
Lad y være en løsning, og se på g(x) = y · e^(−kx). Produktreglen: g′ = y′e^(−kx) − ky · e^(−kx) = 0. Altså er g konstant, g = c, og y = c · e^(kx). ∎ Dermed er der *ingen andre* løsninger. Det er pointen med ordet »fuldstændig«.
## Separation af de variable
y′ = xy skrives {1/y} dy = x dx. Integrér hver side: ln(y) = {x²//2} + k, altså y = c · e^(x²/2). Metoden er kernestof på A.
## Tangenten uden løsning
Går en løsning til y′ = x + y gennem (1, 2), er tangenthældningen 3, og tangenten er y = 3x − 1. Mange eksamensopgaver kræver kun det.
## Hvad betyder c?
Hver værdi af c giver sin egen graf. Tilsammen fylder graferne planen, og de krydser aldrig hinanden. Gennem hvert punkt går der netop én løsning. Derfor er én startbetingelse nok, og derfor kan du altid svare på, *hvilken* løsning der er tale om.
## Linjeelementer
Et **linjeelement** (x₀, y₀; a) er et punkt med en hældning. y′ = x + y giver i (1, 2) hældningen 3. Tegner man mange, ser man løsningerne snige sig igennem som græs i vind. **Eulers metode** følger elementerne i små skridt og virker også, når ingen formel findes.
