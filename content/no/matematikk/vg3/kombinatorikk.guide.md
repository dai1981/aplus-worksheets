## Fire grunnmodeller
| | Rekkefølgen teller | Teller ikke |
| med tilbakelegging | nᵏ | C(n + k − 1, k) |
| uten | {n!//(n − k)!} | C(n, k) = {n!//k!(n − k)!} |
Velg modell før du regner. De fleste feil er riktig utregning i feil rute.
## C(n, k) har mange ansikter
- antall måter å velge k av n
- tall nummer k i rad n i Pascals trekant (begynn på 0)
- koeffisienten foran aⁿ⁻ᵏbᵏ i (a + b)ⁿ
C(n, k) = C(n, n − k): Å velge hvem som blir med, er å velge hvem som *ikke* blir det.
C(n, k) = C(n − 1, k − 1) + C(n − 1, k): Enten er Per med, eller så er han det ikke. Det er et bevis uten algebra.
## Binomialformelen
(2x − 3)⁴: koeffisientene 1, 4, 6, 4, 1. Leddet med x² er 6 · (2x)² · (−3)² = 216x². Ta med både tallet *og* fortegnet i potensen.
::: Komiteen
? Av 7 kvinner og 5 menn velges 5 personer. Hvor mange komiteer har minst 2 av hvert kjønn?
3 kvinner og 2 menn: 35 · 10 = 350
2 kvinner og 3 menn: 21 · 10 = 210
= 560
:::
Fristelsen er å velge 2 av hver og så én til fritt. Da telles samme komité flere ganger.
## Hindre og skilleplanker
Hvor mange måter kan 8 like boller deles på 3 barn? Legg 8 boller og 2 skilleplanker på rekke: C(10, 2) = 45.
## Skuffeprinsippet
Med 13 personer må minst to ha bursdag i samme måned. I Oslo finnes det to personer med nøyaktig like mange hår på hodet. Beviset er bare at det er flere mennesker enn mulige antall.
## Binomisk sannsynlighet
P(k treff av n) = C(n, k) · pᵏ · (1 − p)ⁿ⁻ᵏ. Tre av fem riktige på ren gjetning med fire alternativer: 10 · 0,25³ · 0,75² ≈ 0,088.
## Fargede mønstre i Pascals trekant
Skriv ut 32 rader med et program, og farg alle oddetall. Hvilken kjent fraktal dukker opp? Prøv med tall som er delelige med 3 og 5. Finn også summen av hver rad og summen langs de skrå linjene. Bevis minst én av oppdagelsene dine.
