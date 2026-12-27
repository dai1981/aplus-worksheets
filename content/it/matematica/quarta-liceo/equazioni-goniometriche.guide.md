## Infinite soluzioni, in due famiglie
sen x = {1/2} chiede: quali punti della circonferenza hanno altezza {1/2}? Due: a 30° e a 150°. Poi ogni giro li ritrova.
!draw 320 180 ; o 160 95 72 #eaf4ee ; - 60,95 260,95 K 1.4 ; - 160,12 160,175 K 1.4 ; - 60,59 260,59 R 2.4 ; - 160,95 222,59 O 3 ; - 160,95 98,59 O 3 ; o 222 59 4 K ; o 98 59 4 K ; t 238 50 "30°" 13 O ; t 80 50 "150°" 13 O ; t 276 63 "½" 14 R | Seno: retta orizzontale, due punti simmetrici rispetto all'asse y.
| Equazione | Retta che taglia il cerchio | Soluzioni |
| sen x = a | orizzontale | α, π − α |
| cos x = a | verticale | α, −α |
| tg x = a | per l’origine | α (periodo π) |
Disegna il cerchio e non ti serviranno le formule.
## Quando l’argomento non è x
sen 2x = {√3//2}. Chiama 2x = {π//3} + 2kπ ∨ 2x = {2π//3} + 2kπ, **poi** dividi tutto per 2, anche il periodo: x = {π//6} + kπ ∨ x = {π//3} + kπ. In [0; 2π[ le soluzioni sono 4, non 2. Dividere solo il primo termine è l’errore classico.
## Quattro tipi e la loro chiave
- **Elementari** in un’altra veste: 2sen x − 1 = 0.
- **Di secondo grado** in una funzione: t = sen x, con −1 ≤ t ≤ 1.
- **Miste**: porta tutto a una funzione con sen² = 1 − cos².
- **Omogenee**: sen x = √3 cos x, dividi per cos x: tg x = √3.
Nelle omogenee chiediti prima se cos x = 0 è soluzione. Qui no, perché allora anche il seno sarebbe 0, impossibile.
::: Da mista a una funzione
? 2sen²x + 3cos x − 3 = 0
2(1 − cos²x) + 3cos x − 3 = 0
2cos²x − 3cos x + 1 = 0
cos x = 1 ∨ cos x = {1/2}
= x = 2kπ ∨ x = ±{π//3} + 2kπ
:::
## Non semplificare le soluzioni
sen 2x = sen x → 2 sen x cos x = sen x. Non dividere per sen x: raccogli. sen x (2cos x − 1) = 0, quindi x = kπ ∨ x = ±{π//3} + 2kπ. Dividendo avresti perso tutta la prima famiglia.
## Lineari in seno e coseno
sen x + cos x = 1. Tre strade: angolo aggiunto, √2 sen(x + {π//4}) = 1; sistema con X² + Y² = 1, cioè retta e circonferenza; formule parametriche. La seconda si vede: la retta X + Y = 1 taglia il cerchio in (1; 0) e (0; 1). Soluzioni 2kπ e {π//2} + 2kπ.
## Disequazioni: archi, non numeri
sen x > {1/2}: l’arco **sopra** la retta, da 30° a 150°. cos x ≤ {1/2}: l’arco a **sinistra** della retta verticale: {π//3} ≤ x ≤ {5π//3}. Percorri sempre l’arco in senso antiorario e scrivi gli estremi in quell’ordine.
Prodotti e frazioni: una circonferenza con più anelli, uno per fattore, e la regola dei segni.
## Prova: la ruota panoramica
Una ruota ha raggio 20 m, centro a 22 m, un giro ogni 4 minuti; sali dal punto più basso. Altezza: h = 22 − 20 cos({πt//2}). Per quanti minuti in ogni giro sei sopra i 32 m?
