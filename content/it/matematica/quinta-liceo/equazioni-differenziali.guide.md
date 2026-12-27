## L’incognita è una funzione
Finora cercavi numeri. Adesso cerchi una **legge**: conosci come cambia, vuoi sapere che cos’è. «La velocità con cui il caffè si raffredda è proporzionale alla differenza con la stanza»: è una frase di fisica ed è già un’equazione: T′ = −k(T − Tₐ).
## Verificare è facile
Prima di risolvere, impara a controllare: sostituisci y e y′. y = 5e⁻ˣ, y′ = −5e⁻ˣ = −y. Funziona. Fallo **sempre** alla fine.
## Un campo di frecce
In ogni punto (x; y) l’equazione y′ = … assegna una pendenza. Le soluzioni sono le curve che seguono le frecce. Un punto di partenza ne sceglie una: è il **problema di Cauchy**.
!fn -2 3 -4 6 1 1 e^x 0.4*e^x -0.5*e^x | Tre soluzioni di y′ = y. Non si toccano mai.
## Variabili separabili
Tutto ciò che contiene y da una parte, tutto ciò che contiene x dall’altra.
::: Separare e integrare
? y′ = 2xy, y(0) = 3
{dy/y} = 2x dx
ln |y| = x² + c, y = Ce^(x²)
y(0) = C = 3
= y = 3e^(x²)
:::
Dividendo per y hai escluso y = 0: è una soluzione anche lei. Controlla le soluzioni **costanti** a parte.
La costante nasce come somma e, dopo l’esponenziale, diventa un fattore. y = e^(x²) + 3 è sbagliata.
## Lineari del primo ordine
y′ + a(x)y = b(x). Moltiplica per e^(∫a dx): a sinistra appare la derivata di un prodotto. Con coefficienti costanti, y′ = ay + b, c’è una strada veloce: trova l’**equilibrio** y = −{b/a} e aggiungi Ce^(ax).
## Tre modelli da riconoscere
| Equazione | Comportamento | Esempio |
| y′ = ky | esponenziale | batteri, atomi radioattivi |
| y′ = k(M − y) | sale fino a M | caffè, condensatore |
| y′ = ky(M − y) | curva a S | popolazione con risorse limitate |
La curva a S (**logistica**) sembra esponenziale all’inizio, poi frena. Il flesso è a metà della capacità M: lì la crescita è massima.
## Secondo ordine: molle e oscillazioni
Massa e molla: my″ = −ky. Cerco funzioni che, derivate due volte, tornano uguali con segno opposto: seno e coseno. y = A cos ωt + B sen ωt, ω = √(k/m).
Con l’attrito compare y′ e l’equazione caratteristica decide:
- Δ > 0: torna piano, senza oscillare (porta con ammortizzatore);
- Δ = 0: il ritorno più rapido senza oscillare;
- Δ < 0: oscilla smorzandosi (corda di chitarra).
Servono **due** condizioni iniziali: posizione e velocità.
## In fisica, quest’anno
Circuito RC: RQ′ + {Q/C} = V. Circuito RL: LI′ + RI = V. Caduta con attrito: mv′ = mg − kv. Tre storie, una sola equazione: y′ = k(M − y). Chi la sa risolvere una volta le ha risolte tutte.
## Prova: Eulero con il foglio di calcolo
y′ = y, y(0) = 1, passo 0,1: ogni valore è il precedente + 0,1 · precedente. Dopo 10 passi ottieni circa 2,594, non 2,718. Riprova con passo 0,01. Che cosa stai approssimando?
