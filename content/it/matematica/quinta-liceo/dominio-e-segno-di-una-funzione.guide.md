## Restringere il campo prima di disegnare
Dominio, zeri e segno non richiedono derivate, ma tolgono di mezzo metà del foglio. Colora le zone dove la curva **non** può stare: fuori dal dominio, sopra l’asse dove è negativa, sotto dove è positiva. Quello che resta è un corridoio.
!draw 320 170 ; r 40 20 60 65 #d9d9d9 ; r 100 85 70 65 #d9d9d9 ; r 170 20 60 65 #d9d9d9 ; r 230 85 60 65 #d9d9d9 ; - 40,85 295,85 K 1.6 ; - 170,15 170,155 K 1.6 ; o 100 85 4 R ; o 230 85 4 R ; t 114 78 "−2" 13 R ; t 244 78 "2" 13 R ; t 182 98 "0" 12 K ; t 308 89 "x" 13 K ; t 160 16 "y" 13 K | f(x) = {x² − 4//x}: il grafico passa solo nelle zone bianche.
## Il dominio come lista di allarmi
Scorri la formula da fuori a dentro e scrivi una condizione per ogni allarme. f(x) = {√(4 − x²)//ln(x + 1)}: radicando ≥ 0, argomento > 0, denominatore ≠ 0.
- −2 ≤ x ≤ 2
- x > −1
- x + 1 ≠ 1, cioè x ≠ 0
A sistema: −1 < x < 0 ∨ 0 < x ≤ 2.
| Funzione | Condizione che si dimentica |
| ln(ln x) | ln x > 0, quindi x > 1 |
| {1//eˣ − 1} | eˣ ≠ 1, quindi x ≠ 0 |
| xˣ | x > 0 (si legge e^(x ln x)) |
| arcsen(2x) | −1 ≤ 2x ≤ 1 |
## Non semplificare troppo presto
ln x² e 2 ln x sembrano uguali. Il primo esiste per ogni x ≠ 0, il secondo solo per x > 0. {x² − x//x} vale x − 1, ma manca il punto x = 0. Il dominio si legge sulla formula **originale**.
## Segno: fattori e schema
(x² − 1)eˣ: l’esponenziale è sempre positiva, conta solo x² − 1. Positivo fuori da −1 e 1. x ln x: due fattori, x > 0 nel dominio, ln x > 0 per x > 1. Quindi negativa tra 0 e 1, positiva dopo.
::: Un logaritmo da studiare
? Segno di f(x) = ln(x² − 3)
Dominio: x < −√3 ∨ x > √3
ln(…) > 0 quando x² − 3 > 1, x² > 4
= positiva per x < −2 ∨ x > 2
:::
Tra √3 e 2 è negativa: non dimenticare quella striscia sottile.
## Simmetrie: guardare anche il dominio
Se il dominio non è simmetrico, inutile provare. f(−x) = f(x): metà lavoro. Una funzione dispari definita in 0 passa **per forza** per l’origine: f(0) = −f(0).
Periodiche: studia un solo periodo.
## Leggere un grafico al contrario
All’esame capita spesso: «Ecco il grafico, quale tra queste è la funzione?». Elimina per dominio, poi per zeri, poi per segno. Di solito tre controlli bastano, senza calcolare un solo limite.
## Funzioni a tratti e valore assoluto
f(x) = |x² − 4x|: disegna la parabola, poi rialza la parte sotto l’asse. f(|x|) è diverso: tieni la parte destra e rispecchiala a sinistra. Prova a disegnarle tutte e due sullo stesso foglio.
## Prova: l’identikit
Inventa una funzione con dominio x ≠ 3, uno zero in −1, positiva per x > 3. Dai solo queste tre informazioni a un compagno: quante funzioni diverse trovate?
