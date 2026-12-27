## Arrotolare la retta sul cerchio
Prendi la retta dei numeri e avvolgila sulla circonferenza di raggio 1, partendo da (1; 0) in senso antiorario. Il numero 1 finisce a un arco lungo 1: quello è l’angolo di **1 radiante**, circa 57,3°. Dopo 2π sei tornato al punto di partenza.
Per questo il radiante è la misura naturale: è una lunghezza d’arco divisa per il raggio, senza unità inventate. I 360 gradi sono invece un’eredità dei Babilonesi.
Conversione: 180° ↔ π. 40° = {40π//180} = {2π//9}.
## Coseno e seno sono le coordinate
!draw 320 190 ; o 150 95 75 #eaf4ee ; - 50,95 260,95 K 1.4 ; - 150,10 150,182 K 1.4 ; - 150,95 203,42 O 3 ; - 203,42 203,95 R 3 ; - 150,95 203,95 B 3.6 ; o 203 42 4 K ; t 216 36 "P" 14 K ; t 187 82 "sen" 12 R ; t 176 112 "cos" 13 B ; t 168 66 "1" 13 O ; t 268 99 "x" 13 K ; t 160 14 "y" 13 K | P = (cos α; sen α). Tutto il resto si ricava da qui.
Pitagora sul triangolino: sen²α + cos²α = 1. Non è una formula da imparare: è il raggio.
Segni: guarda in quale quadrante sta P. Il seno è l’altezza, quindi è positivo sopra; il coseno è l’ascissa, quindi è positivo a destra.
## I valori notevoli da due triangoli
45°: mezzo quadrato, {√2//2} e {√2//2}. 30° e 60°: mezzo triangolo equilatero, {1/2} e {√3//2}. Per ricordare i seni di 0°, 30°, 45°, 60°, 90°: {√0//2}, {√1//2}, {√2//2}, {√3//2}, {√4//2}.
## Archi associati: riflessi, non formule
| Angolo | Da α con | Cambia |
| 180° − α | specchio sull’asse y | solo il coseno |
| 180° + α | mezzo giro | tutti e due |
| −α | specchio sull’asse x | solo il seno |
| 90° − α | specchio su y = x | si scambiano |
sen 210° = sen(180° + 30°) = −{1/2}. Trova l’angolo **acuto di riferimento**, poi il segno dal quadrante.
## Le tre onde
!fn 0 6.3 -1.5 1.5 1 0.5 sin(x) cos(x) | Verde seno, arancio coseno: stessa onda, spostata di {π/2}.
Il seno parte da 0, il coseno da 1. La tangente ha periodo π e asintoti dove il coseno si annulla. È la lunghezza del segmento staccato sulla retta tangente x = 1.
y = 3 sen(2x): ampiezza 3, periodo {2π//2} = π. Il numero davanti a x **divide** il periodo.
::: Conoscendone uno
? tg α = −2, α nel IV quadrante. Trova seno e coseno.
sen α = −2 cos α
4cos²α + cos²α = 1, cos²α = {1/5}
IV quadrante: coseno positivo
= cos α = {√5//5}, sen α = −{2√5//5}
:::
## Funzioni inverse
arcsen {1/2} = {π//6}: la calcolatrice restituisce **un** angolo tra −{π//2} e {π//2}. Ma anche {5π//6} ha seno {1/2}. Trovare gli altri tocca a te: è l’argomento del capitolo sulle equazioni.
Controlla sempre se la calcolatrice è in DEG o in RAD: sen 30 in radianti fa −0,988.
## Prova: la lunghezza del giorno
Cerca le ore di luce nella tua città nei dodici mesi. Disegna il grafico: è quasi un’onda. Trova valore medio, ampiezza, periodo e mese di massimo, poi scrivi la formula.
