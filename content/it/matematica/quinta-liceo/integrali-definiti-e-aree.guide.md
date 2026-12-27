## Sommare strisce infinite
Quanto spazio c’è sotto una curva? Tagliala in rettangoli sottili e somma. Più sono sottili, minore è l’errore. Il limite è l’integrale: il simbolo ∫ è una S allungata, la S di somma, scelta da Leibniz.
!draw 330 170 ; r 60 118 35 22 #cfe6d8 ; r 95 100 35 40 #cfe6d8 ; r 130 78 35 62 #cfe6d8 ; r 165 56 35 84 #cfe6d8 ; r 200 38 35 102 #cfe6d8 ; - 40,140 270,140 K 1.8 ; c R 3 "M52 124C110 108 150 60 244 28" ; t 60 156 "a" 14 K ; t 235 156 "b" 14 K ; t 258 28 "f" 15 R | Cinque rettangoli: la somma è vicina all’area, ma non uguale.
## Il teorema che unisce i due mondi
Tangenti e aree sembrano problemi estranei. Definisci A(x) = area da a fino a x. Allargando di h aggiungi una striscia di area circa f(x) · h. Quindi {A(x + h) − A(x)//h} → f(x): **la derivata dell’area è la funzione**. Per questo per calcolare un’area basta una primitiva.
Se l’estremo è una funzione, serve la catena: la derivata di ∫ da 0 a x² di f(t) dt è f(x²) · 2x.
## Area non è integrale
∫ da 0 a 2π di sen x = 0: la parte sopra e quella sotto si cancellano. L’**area** però è 4.
| Domanda | Che cosa calcolo |
| valore dell’integrale | tutto insieme, con segno |
| area | spezzo negli zeri, valori assoluti |
| spostamento | integrale della velocità |
| distanza percorsa | integrale del valore assoluto di v |
## Tra due curve
Sopra meno sotto, tra le intersezioni. Non importa dove sta l’asse x: la differenza è sempre positiva.
::: Parabola e retta
? Area tra y = x² e y = x + 2
Intersezioni: x² − x − 2 = 0, x = −1 e x = 2
∫ (x + 2 − x²) dx = {x²//2} + 2x − {x³//3}
In 2: {10/3}; in −1: −{7/6}
= {9/2}
:::
Controllo con Archimede: {|a|(x₂ − x₁)³//6} = {27/6} = {9/2}. Due secondi.
Se le curve si incrociano tre volte, spezza: sopra e sotto si scambiano.
## Usare le simmetrie
Su [−a; a] una funzione dispari ha integrale 0, una pari il doppio di [0; a]. ∫ da −3 a 3 di (x³ cos x) dx = 0, senza calcolare niente.
## Volumi
**Rotazione attorno a x**: dischi di raggio f(x): π∫f² dx. **Attorno a y**: gusci: 2π∫x f(x) dx. **Per sezioni**: ∫S(x) dx, con S area della sezione. All’esame la terza compare con frasi come «le sezioni con piani perpendicolari all’asse x sono quadrati»: S = f(x)².
Prova con y = √(r² − x²): ottieni {4/3}πr³. La formula della sfera, finalmente **dimostrata**.
## Impropri
∫ da 1 a +∞ di {1//x²} dx = lim (1 − {1/b}) = 1. Area finita, base infinita. Con {1/x} invece diverge. La differenza tra le due curve sembra minima, ma l’infinito la vede.
## Valor medio
{1//b − a}∫f: l’altezza del rettangolo con la stessa area. La temperatura media di una giornata è questo, non (max + min) : 2.
## Prova: la tromba di Torricelli
Fai ruotare y = {1/x}, x ≥ 1, attorno all’asse x. Calcola il volume. La superficie invece è infinita: si potrebbe riempire di vernice, ma non verniciare! Torricelli lo scoprì nel 1641. Dove sta l’inganno?
