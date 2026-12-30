## Den harmoniske svingning
**f(x) = A · sin(ωx + φ) + k.** Fire tal, fire virkninger:
| Tal | Betyder |
| A | amplitude, største udsving |
| ω | vinkelhastighed, periode T = {2π//ω} |
| φ | forskydning, til venstre når φ > 0 |
| k | midterlinjen |
Største værdi er k + A, mindste er k − A.
!fn 0 360 -3 5 90 1 3*sin(2*x*0.01745329)+1 ~1 45,4 135,-2 | y = 3 sin(2x) + 1 med x i grader. Midterlinje 1, amplitude 3, periode 180°.
## Fra graf til forskrift
::: Aflæs fire ting
? Største 28, mindste 10, periode 14 timer
k = (28 + 10) : 2 = 19
A = (28 − 10) : 2 = 9
ω = 2π : 14 = {π//7}
= T(t) = 19 + 9 sin({π//7} · t)
:::
Tjek fasen til sidst: Hvor går kurven *opad* gennem midterlinjen? Er det i t = 0, er φ = 0.
## Afledet af en svingning
(A sin(ωx + φ))′ = Aω cos(ωx + φ). Væksten er størst, når kurven krydser midterlinjen, og nul i toppen. Tænk på en gynge: hurtigst i bunden, stille øverst.
## Sinus eller cosinus?
cos(x) = sin(x + {π//2}). De er samme kurve, forskudt en kvart periode. Begynder dine data i en *top*, er cosinus det nemmeste valg.
## Lyd
Kammertonen A er 440 Hz: 440 svingninger i sekundet, altså T = {1/440} s og ω = 880π. Amplituden er lydstyrken. Spiller to instrumenter 440 og 442 Hz samtidig, hører du lyden dunke to gange i sekundet. Kan du se det på grafen for summen?
## Faldgrube: forskydningen
sin(2x + π) er forskudt {π//2} til venstre, ikke π. Sæt ω uden for parentes først: 2(x + {π//2}). Så står forskydningen frit fremme.
## Tidevand ved Esbjerg
Mellem høj- og lavvande er der cirka 6,2 timer, så perioden er 12,4 timer. Forskellen er omkring 1,5 m. Altså A = 0,75 og ω = 2π : 12,4 ≈ 0,507. Find målte vandstande på nettet, lav en sinusregression, og se, hvor godt modellen rammer. Vinden kan flytte vandet en meter, og den står ikke i formlen. Skriv det som en begrænsning.
