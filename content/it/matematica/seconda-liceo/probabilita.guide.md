## Tre definizioni, tre situazioni
| Definizione | Quando | Esempio |
| classica | casi ugualmente possibili | dado, carte |
| frequentista | molte prove ripetute | difetti in fabbrica |
| soggettiva | evento unico | esito di una partita |
La definizione **classica** ha un difetto: usa «ugualmente possibili», cioè ugualmente probabili, per definire la probabilità. È circolare. Per questo nel Novecento Kolmogorov scelse un’altra strada: tre assiomi, da cui si deduce tutto.
## Costruire lo spazio dei casi
Prima di contare i favorevoli, descrivi **tutti** i casi. Due dadi: 36 coppie ordinate, non 21. (2; 5) e (5; 2) sono casi diversi anche se i dadi sembrano identici.
!cells dadi: 1 2 3 4 5 6 / 1: 1 2* 3 4* 5 6* / 2: 2* 4* 6* 8* 10* 12* / 3: 3 6* 9 12* 15 18* / 4: 4* 8* 12* 16* 20* 24* / 5: 5 10* 15 20* 25 30* / 6: 6* 12* 18* 24* 30* 36* noidx | Prodotti dei due dadi. Verdi i pari: 27 su 36.
Prodotto pari: {27/36} = {3/4}. O più in fretta: è dispari solo se lo sono tutti e due, {1/2} · {1/2} = {1/4}.
## Unione e intersezione
Mazzo di 40 carte: coppe **o** figura. 10 + 12 − 3 = 19: {19/40}. Le 3 figure di coppe stanno in tutti e due gli insiemi.
Incompatibili non vuol dire indipendenti! Se A e B sono incompatibili e uno accade, l’altro **non può** accadere: sono dipendentissimi.
## Probabilità condizionata
P(A | B) è la probabilità di A **sapendo** B: lo spazio si restringe a B.
P(A | B) = {P(A ∩ B)//P(B)}. Quindi P(A ∩ B) = P(B) · P(A | B): è la regola dei rami dell’albero.
Indipendenti: sapere B non cambia niente, P(A | B) = P(A).
::: Estrazioni successive
? Urna: 6 rosse e 4 blu, due estrazioni senza reimmissione. Probabilità di due colori diversi?
R poi B: {6/10} · {4/9} = {24/90}
B poi R: {4/10} · {6/9} = {24/90}
{48/90}
= {8/15}
:::
## Almeno uno
Pietro ce la fa con probabilità 0,1, Luca con 0,4, in modo indipendente. Almeno uno: 1 − 0,9 · 0,6 = 0,46. Non 0,5: la somma conta due volte il caso in cui riescono entrambi (0,04).
## Un test medico
Una malattia colpisce 1 persona su 100. Il test è positivo nel 95% dei malati e nel 5% dei sani. Risulti positivo: sei malato al 95%?
Prendi 10 000 persone: 100 malate (95 positive), 9900 sane (495 positive). Positivi 590, malati 95: circa il **16%**. L’intuizione sbaglia perché dimentica quanto sono numerosi i sani.
## Speranza matematica
Gioco: paghi 2 €, con {1/6} vinci 9 €. Ricevi in media 9 · {1/6} = 1,50 €. Perdi 50 centesimi a partita, in media. Nessuna strategia cambia questo segno.
## Prova: il cavaliere de Méré
Che cosa è più probabile: almeno un 6 in 4 lanci di un dado, o almeno un doppio 6 in 24 lanci di due dadi? Il cavaliere de Méré lo chiese a Pascal nel 1654. Calcola con la probabilità contraria: la differenza è piccola, ma decisiva.
