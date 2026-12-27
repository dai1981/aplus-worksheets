## Il seno non è lineare
sen(30° + 60°) = 1, ma sen 30° + sen 60° ≈ 0,5 + 0,87 = 1,37. Un seno non può nemmeno valere 1,37! Serve una formula vera.
## Una sola da dimostrare
Prendi P(cos α; sen α) e Q(cos β; sen β) sulla circonferenza. L’angolo tra i due raggi è α − β. Calcola la distanza PQ² in due modi: con le coordinate ottieni 2 − 2(cos α cos β + sen α sen β); ruotando la figura finché Q va in (1; 0) ottieni 2 − 2 cos(α − β). Uguaglia:
cos(α − β) = cos α cos β + sen α sen β.
Tutte le altre vengono da questa, in cascata.
!flow cos(α−β) ; cos(α+β) ; sen(α+β) ; sen_2α | β → −β, poi angoli complementari, poi β = α.
## L’albero genealogico
| Voglio | Come la ottengo |
| cos(α + β) | β diventa −β |
| sen(α + β) | cos(90° − (α + β)) |
| sen 2α, cos 2α | β = α nell’addizione |
| sen²α = {1 − cos 2α//2} | ricavata da cos 2α |
| bisezione | la precedente con {α//2} |
Se in un compito dimentichi una formula, la ricostruisci in un minuto.
## Tre facce di cos 2α
cos²α − sen²α = 1 − 2sen²α = 2cos²α − 1. Scegli quella che fa sparire ciò che ti dà fastidio. In 1 + cos 2α usa la terza: 2cos²α. In 1 − cos 2α la seconda: 2sen²α.
## Attenzione ai quadranti
::: Dati seno e quadrante
? sen α = −{12/13}, α nel III quadrante. Calcola sen 2α e cos {α//2}.
cos α = −{5/13}
sen 2α = 2 · (−{12/13}) · (−{5/13}) = {120/169}
{α//2} sta tra 90° e 135°: coseno negativo
cos {α//2} = −√{(1 − 5/13)//2} = −√(4/13)
= {120/169} e −{2√13//13}
:::
Nella bisezione il ± non è una scelta libera: guarda dove cade **{α//2}**, non α.
## Tangente e angolo tra rette
Una retta ha m = tg α. L’angolo tra due rette: tg γ = {m − m′//1 + mm′}. Se 1 + mm′ = 0, la tangente non esiste: γ = 90°. Ecco da dove viene la condizione di perpendicolarità.
Per y = 3x e y = {1/2}x: tg γ = {2,5//2,5} = 1, γ = 45°.
## Onde che si sommano
a sen x + b cos x è **sempre** un’unica onda R sen(x + φ), con R = √(a² + b²). sen x + √3 cos x = 2 sen(x + {π//3}): massimo 2, senza derivate.
!fn 0 6.3 -2.5 2.5 1 0.5 sin(x) 1.732*cos(x) sin(x)+1.732*cos(x) | La somma (blu) ha ampiezza 2, non 1 + 1,73.
## Verificare un’identità
Lavora su **un** membro solo, di solito il più complicato. Trasforma tangenti in seno e coseno, cerca 1 = sen² + cos². Non «spostare» termini da una parte all’altra: daresti per vero ciò che devi dimostrare. Prima, un test con α = 30° ti dice se vale la pena.
## Prova: la nota di battimento
Con prostaferesi, sen 440t + sen 444t = 2 sen 442t · cos 2t. Che cosa fa il coseno al volume del suono? Spiega come un accordatore usa questo effetto.
