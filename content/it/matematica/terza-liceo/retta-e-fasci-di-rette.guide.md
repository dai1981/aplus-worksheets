## Una lettera che muove la retta
y + 4 = m(x − 3). Fissato m, una retta. Lasciando m libero, **tutte** le rette per (3; −4), tranne una: la verticale x = 3. È la prima cosa da ricordare sui fasci propri: la verticale si controlla a parte.
!fn -2 6 -8 4 1 2 x-7 -x-1 0.3*x-4.9 .C,3,-4 | Tre rette del fascio di centro C(3; −4).
## Riconoscere il fascio da un’equazione con k
(k + 1)x + (k − 2)y − 3k + 3 = 0. Raccogli k: k(x + y − 3) + (x − 2y + 3) = 0. Ecco le due **generatrici**. Se si incontrano, il fascio è proprio e il centro è il loro punto comune: x + y = 3 e x − 2y = −3 danno C(1; 2).
Il centro annulla tutte e due le parentesi, quindi verifica l’equazione per **ogni** k.
| Generatrici | Fascio |
| incidenti | proprio: centro nel punto comune |
| parallele | improprio: tutte parallele |
## Trovare la retta giusta
Ogni richiesta diventa un’equazione in k.
- Passa per P: sostituisci le coordinate.
- Parallela a una retta: uguaglia i coefficienti angolari.
- Perpendicolare: aa′ + bb′ = 0.
- Dista 2 dall’origine: formula della distanza, spesso due soluzioni.
::: Con la distanza
? Tra le rette per P(0; 5) trova quelle a distanza 3 dall’origine.
y = mx + 5, cioè mx − y + 5 = 0
{5//√(m² + 1)} = 3, quindi m² + 1 = {25/9}
m² = {16/9}
= y = ±{4/3}x + 5
:::
Anche la verticale x = 0? Dista 0 dall’origine: no.
## La formula della distanza, spiegata
Da P scendi in verticale fino alla retta: un segmento lungo {|ax₀ + by₀ + c|//|b|}. La distanza vera è un cateto del triangolo rettangolo che si forma, e l’angolo della retta porta il fattore {|b|//√(a² + b²)}. Moltiplicando, |b| si semplifica.
Il valore assoluto serve perché l’espressione è positiva da una parte della retta e negativa dall’altra. Anzi: il **segno** dice da che parte sei.
## Bisettrici come luogo
I punti equidistanti da due rette: uguaglia le due distanze. Il valore assoluto dà due casi, quindi due bisettrici, **sempre perpendicolari** tra loro. Per 3x − 4y = 0 e y = 0: 3x − 4y = ±5y, cioè x = 3y e y = −3x.
## Area con le coordinate
½ |x_A(y_B − y_C) + x_B(y_C − y_A) + x_C(y_A − y_B)|. Se viene 0, i punti sono allineati: è anche un test rapido.
## Disequazioni nel piano
2x + y < 4 è un **semipiano**. Disegna la retta, prova un punto facile come l’origine: 0 < 4 è vera, quindi tieni la parte dell’origine. Più disequazioni insieme danno un poligono: è la base della programmazione lineare.
## Prova: il faro
Una nave viaggia lungo la retta x + 2y = 10 (in miglia). Un faro sta in F(1; 1). Quanto si avvicina al massimo? In quale punto? Trova la risposta in due modi diversi.
