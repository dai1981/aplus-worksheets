## Due condizioni, un punto
Ogni equazione in x e y ha infinite soluzioni: una retta. Chiedere che valgano **tutte e due** vuol dire cercare il punto comune.
!fn -1 6 -2 6 1 1 5-x x-1 .P,3,2 | x + y = 5 e x − y = 1 si incontrano in (3; 2).
| Rette | Rapporti | Sistema |
| incidenti | {a//a′} ≠ {b//b′} | determinato |
| parallele | {a//a′} = {b//b′} ≠ {c//c′} | impossibile |
| coincidenti | tutti uguali | indeterminato |
Guarda i rapporti **prima** di calcolare: ti eviti pagine inutili.
## Quale metodo?
- Un coefficiente è 1 o −1: **sostituzione**.
- Coefficienti uguali o opposti: **riduzione**.
- Numeri brutti o parametri: **Cramer**.
- y già isolata in tutte e due: **confronto**.
Non esiste il metodo migliore, esiste quello meno faticoso per quel sistema.
## Riduzione con metodo
::: Preparare i coefficienti
? 3x + 2y = 16 e 5x − 3y = 14
Prima per 3: 9x + 6y = 48
Seconda per 2: 10x − 6y = 28
Sommo: 19x = 76, x = 4
12 + 2y = 16, y = 2
= (4; 2)
:::
Verifica in tutte e due: 12 + 4 = 16; 20 − 6 = 14.
## Cramer: da dove viene
Applica la riduzione a ax + by = c e a′x + b′y = c′ con le lettere: (ab′ − a′b)x = cb′ − c′b. Il numero davanti a x è il **determinante** D. Se è zero non puoi dividere: ecco perché D = 0 separa i casi.
!cells a* b! / a’! b’* noidx | D: prodotto della diagonale verde meno quello della diagonale arancio.
Per D di x sostituisci la colonna di x con i termini noti; per D di y quella di y.
## Tre incognite
Tre equazioni: usa la prima per eliminare z dalle altre due, risolvi il sistema 2 × 2, poi torna indietro. Geometricamente cerchi il punto comune di tre piani: lo spigolo di una stanza.
## Dal testo al sistema
«58 biglietti, interi 12 €, ridotti 7 €, incasso 646 €.» Due incognite, due frasi, due equazioni: x + y = 58 (quanti) e 12x + 7y = 646 (quanto). Una conta i biglietti, l’altra i soldi: non mescolarle. x = 48, y = 10.
Un controllo a mente: se fossero tutti ridotti, 406 €. Mancano 240 €, e ogni intero ne porta 5 in più: 48. È il metodo antico della **falsa posizione**.
## Sistemi con parametro
x + ky = 1 e kx + y = 1. D = 1 − k². Se k ≠ ±1 è determinato. k = 1: due rette uguali, indeterminato. k = −1: x − y = 1 e −x + y = 1, impossibile.
## Prova: polli e conigli
In un cortile ci sono polli e conigli: 35 teste e 94 zampe. È un problema cinese di molti secoli fa. Risolvilo con un sistema e poi senza equazioni, immaginando che tutti i conigli si alzino su due zampe.
