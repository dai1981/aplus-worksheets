## Banken som regner hele tida
Sett inn 1 kr til 100 % rente. Årlig rente gir 2 kr. Halvårlig: 1,5² = 2,25. Månedlig: (1 + {1/12})¹² ≈ 2,613. Hvert sekund: nesten 2,71828. Lenger kommer du ikke. Grensen heter **e**.
| n ganger i året | (1 + 1/n)ⁿ |
| 1 | 2 |
| 12 | 2,6130 |
| 365 | 2,7146 |
| 10 000 | 2,7181 |
## Funksjonen som er sin egen vekst
Alle aˣ har en derivert som er proporsjonal med seg selv. For e er faktoren nøyaktig 1: (eˣ)′ = eˣ.
!fn -3 3 0 9 1 1 e^x ~x+1@-1:3 .A,0,1 | Tangenten i (0, 1) har stigning 1.
For andre grunntall: aˣ = e^(x ln a), og (aˣ)′ = aˣ · ln a. For 2ˣ er faktoren 0,693.
## ln går motsatt vei
eˣ = 7 ⇔ x = ln 7. Grafene er speilbilder om linja y = x. (ln x)′ = {1/x}, og ln x finnes bare for positive x.
::: Avkjøling
? T(t) = 20 + 60e^(−0,05t), med t i minutter. Når er temperaturen 40 °C, og hvor fort synker den da?
60e^(−0,05t) = 20, e^(−0,05t) = {1/3}
t = ln 3 : 0,05 ≈ 22
T′(t) = −3e^(−0,05t) = −3 · {1/3}
= Etter 22 min, med 1 grad per minutt
:::
Legg merke til at farten er 0,05 ganger *forskjellen* på 20 grader.
## Vanlige snubletråder
- (e³ˣ)′ = 3e³ˣ, ikke e³ˣ.
- (e²)′ = 0, for e² er et tall.
- ln(a + b) er ikke ln a + ln b.
- e^(2 ln x) = x².
## Logistisk vekst
N(t) = {B//1 + Ce^(−kt)} vokser eksponentielt først og flater ut mot **bæreevnen** B. Veksten er størst ved halve B. Modellen passer for rykter, sykdom og salg av nye produkter.
## Fra prosent til e
En vekst på 5 % i året kan skrives 1,05ᵗ eller e^(0,0488t), for ln 1,05 ≈ 0,0488. De to er *samme* funksjon. Den første er lettest å tolke, den andre lettest å derivere. Tallet 0,0488 er den momentane veksten: Akkurat nå øker mengden med 4,88 % av seg selv per år, og fordi veksten også vokser, blir det 5 % når året er omme.
## Et rykte i klassen
Simuler: 30 elever, én kjenner et rykte. Hver runde møter alle en tilfeldig annen. Vet én av dem det, vet begge. Noter antallet per runde, og tegn grafen. Tilpass en logistisk funksjon. Hvor er veksten størst? Hva endres hvis fem elever aldri forteller noe videre?
