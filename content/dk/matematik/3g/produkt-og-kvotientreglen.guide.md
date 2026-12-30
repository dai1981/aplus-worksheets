## Beviset for produktreglen
Differenskvotienten er {(f(x + h)g(x + h) − f(x)g(x))//h}. Tricket er at trække f(x)g(x + h) fra og lægge det til igen. Så kan brøken deles i to: {(f(x + h) − f(x))//h} · g(x + h) + f(x) · {(g(x + h) − g(x))//h}. Lad h → 0: **f′ · g + f · g′**. ∎
Censor vil spørge: Hvorfor går g(x + h) mod g(x)? Fordi en differentiabel funktion er *kontinuert*.
!grid 0,0,7,5 7,0,1,5 0,5,7,1 | Et rektangel, der vokser lidt i begge retninger, får en strimmel på hver side: f′ · g og f · g′. Hjørnet er så lille, at det forsvinder.
::: Produkt med eˣ
? x² · eˣ
2x · eˣ + x² · eˣ
= eˣ(x² + 2x)
:::
## Kvotientreglen
({f/g})′ = {(f′ · g − f · g′)//g²}. Rækkefølgen er vigtig på grund af minusset.
::: Kvotient
? {x//(x + 1)}
{(1 · (x + 1) − x · 1)//(x + 1)²}
= {1//(x + 1)²}
:::
## Kan du slippe?
| Udtryk | Nemmere vej |
| {(x² + 3x)//x} | forkort til x + 3 |
| {5//x²} | skriv 5x⁻² |
| 7 · eˣ | konstant foran |
| x(x + 2) | gang ud |
Den dygtige bruger reglen *sjældnere* end den flittige.
## (tan x)′
tan x = {sin x//cos x}. Kvotientreglen giver {(cos²x + sin²x)//cos²x} = {1//cos²x}. Grundrelationen gør arbejdet. Et fint lille bevis at have i baghånden.
## Hold øje med fortegnet
g′ i kvotientreglen får et minus foran sig. Er g′ selv negativ, bliver minus og minus til plus. Skriv parenteser i tælleren, indtil alt er på plads: (−2)(4x + 3) − (−2x − 5) · 4 = 14. Den afledede af {(−2x − 5)//(4x + 3)} er altså {14//(4x + 3)²}, og den er positiv overalt, hvor funktionen er defineret. Så vokser f på hver gren.
## Nævneren ganges ikke ud
Lad (4x + 3)² stå. Fortegnet er tydeligt, og næste skridt bliver lettere.
## Maksimal koncentration
En pille giver koncentrationen C(t) = 4t · e^(−0,5t) mg/L efter t timer. C′(t) = 4e^(−0,5t) · (1 − 0,5t). Den er nul for t = 2 timer, og C(2) = 8e⁻¹ ≈ 2,9 mg/L. eˣ-faktoren kan sættes udenfor, og den bliver aldrig nul. Så er det kun parentesen, der skal løses.
