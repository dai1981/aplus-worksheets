## Rektangelet som vokser
La u og v være sidene i et rektangel. Begge vokser litt. Arealet øker med en stripe u′ · v og en stripe u · v′. Hjørnet er så lite at det forsvinner i grensen. Derfor: **(uv)′ = u′v + uv′**.
Hadde regelen vært u′v′, ville x · x fått den deriverte 1 i stedet for 2x.
## Kvotienten
{u/v}: (u/v)′ = {u′v − uv′//v²}. Rekkefølgen betyr noe, på grunn av minustegnet. Telleren deriveres først.
| Funksjon | Regel | Derivert |
| x³ · ln x | produkt | 3x² ln x + x² |
| x · e^(−2x) | produkt og kjerne | (1 − 2x)e^(−2x) |
| {x//x² + 1} | kvotient | {1 − x²//(x² + 1)²} |
| tan x = {sin x//cos x} | kvotient | {1//cos²x} |
!fn 0 6 -0.2 0.6 1 0.2 x*e^(-x) .T,1,0.368 | f(x) = xe⁻ˣ har toppunkt i x = 1, der (1 − x)e⁻ˣ er null.
::: Medisin i blodet
? Konsentrasjonen er c(t) = 8t · e^(−0,5t) mg/l, t i timer. Når er den størst?
c′(t) = 8e^(−0,5t) − 4t e^(−0,5t)
Faktoriser: (8 − 4t)e^(−0,5t)
Eksponentialfaktoren er aldri null
= Etter 2 timer, med c(2) = 16 : e ≈ 5,9 mg/l
:::
**Faktoriser** alltid ut e-faktoren. Da blir likningen f′(x) = 0 enkel.
## Må du bruke regelen?
- x²(x + 3): Gang ut, så slipper du.
- {x² + 5x//x}: Forkort.
- {7//x²}: Skriv 7x⁻².
- {x²//7}: 7 er et tall. Bare {2x/7}.
Den beste regelen er ofte ingen regel.
## Delvis integrasjon
Produktregelen baklengs: ∫ u v′ = uv − ∫ u′v. Med u = x og v′ = eˣ: ∫ xeˣ dx = xeˣ − eˣ + C. Velg u slik at den blir *enklere* når den deriveres.
## Før det pent
Skriv opp u, u′, v og v′ i en liten firkant før du setter inn. Bruk parentes rundt hele v′-leddet i kvotientregelen, for minustegnet gjelder alt som kommer etter. La nevneren stå som et kvadrat. Den skal nesten aldri ganges ut, og siden den er positiv, er det telleren alene som bestemmer fortegnet til den deriverte.
## Tre faktorer
Finn en regel for (uvw)′ ved å bruke produktregelen to ganger. Gjett mønsteret for fire. Bruk det til å derivere x(x − 1)(x − 2)(x − 3) i x = 2 nesten uten å regne. Hvorfor er alle leddene unntatt ett lik null?
