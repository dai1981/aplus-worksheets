## Il segno di f′ racconta la salita
Cammini sul grafico da sinistra a destra. f′ > 0: sali. f′ < 0: scendi. Dove passi da salita a discesa c’è una cima.
!cells x: x<−1 −1<x<1 x>1 / f′: +* − +* / f: sale scende sale noidx | f(x) = x³ − 3x: massimo in −1, minimo in 1.
f′ = 0 **da sola non basta**: x³ in 0 ha un pianerottolo, poi continua a salire. Serve il cambio di segno.
E può esserci un massimo dove f′ non esiste: −|x| in 0. Quindi i candidati sono tre: punti stazionari, punti di non derivabilità, estremi dell’intervallo.
## Relativo e assoluto
Una collina può essere la più alta dei dintorni e più bassa dell’Etna. In [a; b] fai la lista dei candidati, calcola f in ognuno, confronta. Niente studio del segno.
::: Assoluti in un intervallo
? f(x) = x³ − 3x in [0; 3]
Stazionario interno: x = 1 (−1 è fuori)
f(0) = 0, f(1) = −2, f(3) = 18
= massimo 18 in 3, minimo −2 in 1
:::
## La derivata seconda: come sterzi
f″ > 0: la curva gira a sinistra, conca verso l’alto. f″ < 0: gira a destra. Il **flesso** è l’istante in cui il volante è dritto e passa dall’altra parte. Lì la tangente attraversa la curva.
| | Segnale | Significato |
| massimo | f′ da + a − | cima |
| minimo | f′ da − a + | fondo |
| flesso | f″ cambia segno | cambia la curvatura |
«L’inflazione rallenta»: i prezzi salgono ancora (f′ > 0), ma sempre meno (f″ < 0). I giornali parlano spesso di derivate seconde.
## Ottimizzare: il metodo
!steps figura e variabile ; vincolo ; funzione e limiti ; f′ = 0 ; risposta | Il difficile sono i primi tre passi, non la derivata.
::: La scatola
? Da un cartone quadrato di lato 12 cm si tagliano quattro quadratini di lato x agli angoli e si piega. Quale x dà il volume massimo?
V = x(12 − 2x)², 0 < x < 6
V′ = (12 − 2x)(12 − 6x)
x = 2 (x = 6 annulla il volume)
= x = 2 cm, V = 128 cm³
:::
Controlla i limiti: x deve avere senso **geometrico**.
## Scorciatoie intelligenti
- Una distanza è minima quando lo è il suo **quadrato**: via la radice.
- Costanti positive davanti si possono ignorare.
- Se la funzione è una parabola, usa il vertice.
- Prodotto con somma costante: massimo quando i fattori sono uguali.
## La lattina
Cilindro di volume fissato con superficie minima: esce h = 2r, altezza uguale al diametro. Le lattine da bibita sono più strette: contano anche la presa della mano, il trasporto, lo spessore dei coperchi. Il modello è giusto, ma ha dimenticato qualcosa.
## Snell e la luce
Un bagnino corre a 7 m/s e nuota a 2 m/s. La via più veloce non è la retta. Derivando il tempo si trova {sen α//7} = {sen β//2}: è la legge di rifrazione. Anche la luce segue il percorso di tempo minimo.
## Prova: la lattina vera
Misura altezza e diametro di tre barattoli in cucina. Quale si avvicina di più a h = 2r? Calcola quanta latta si risparmierebbe con la forma ideale a parità di volume.
