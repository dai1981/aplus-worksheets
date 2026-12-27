## Perché 3 + 4 può fare 5
Cammina 3 passi verso est e 4 verso nord. Hai fatto 7 passi, ma sei a **5** passi dal punto di partenza. Gli spostamenti non si sommano come le monete: hanno una direzione. Grandezze così si chiamano **vettori**.

!draw 330 190 ; > 60,160 180,160 B "3" ; > 180,160 180,20 G ; > 60,160 176,24 R ; t 196 92 "4" 15 G ; t 102 84 "5" 16 R | Il vettore rosso è la somma, detta risultante.

## Sommare
- **Punta-coda**: metti l’inizio del secondo sulla punta del primo.
- **Parallelogramma**: partenza comune, la diagonale è la somma.

Il modulo della risultante sta sempre tra la **differenza** e la **somma** dei moduli. Con forze da 6 N e 8 N puoi ottenere qualsiasi valore da 2 N a 14 N.

## Scomporre: l’operazione al contrario
Un vettore di modulo F che forma un angolo α con l’asse x ha componenti:

Fx = F · cos α
Fy = F · sen α

::: Il trolley
? Tiri un trolley con 40 N a 60° dal pavimento. Quale parte della forza lo fa avanzare?
Fx = 40 · cos 60° = 40 · 0,5 = 20 N
Fy = 40 · sen 60°, cioè circa 34,6 N, lo alleggerisce.
= Solo 20 N spingono in avanti. Allungare il manico abbassa l’angolo e aumenta Fx.
:::

## Il peso
P = m · g, con g = 9,8 N/kg. È verticale, verso il basso. La massa è uno scalare e non cambia; il peso è un vettore e cambia da luogo a luogo: 9,78 N/kg all’equatore, 9,83 ai poli.

## La molla di Hooke
!cells noidx F_(N): 1 2 3 4 / x_(cm): 2,5 5 7,5 10 | Dati di laboratorio: raddoppia la forza, raddoppia l’allungamento.

Il rapporto F : x è costante: è la **costante elastica** k. Qui 1 N : 0,025 m = 40 N/m. Più k è grande, più la molla è rigida. La legge F = k · x vale solo finché la molla torna com’era.

## L’attrito
Fino a un certo punto l’attrito **statico** si adatta: spingi con 5 N, risponde con 5 N. Il valore massimo è μₛ · Fpremente. Quando il corpo scivola, l’attrito **dinamico** è un po’ minore e quasi costante.

::: Spostare l’armadio
? Armadio da 80 kg, μₛ = 0,5, μd = 0,3. Quale forza per farlo partire, quale per mantenerlo in moto uniforme?
Peso: 80 · 9,8 = 784 N
Partenza: 0,5 · 784 = 392 N
In moto: 0,3 · 784 = 235,2 N
= 392 N, poi bastano circa 235 N. Per questo parte «di scatto».
:::

!fn 0 8 0 6 1 1 x@0:4 3@4.2:8 4,4  | In orizzontale la forza che applichi, in verticale l’attrito (unità arbitrarie). Fino al massimo cresce con la spinta, poi cala al valore dinamico.

## Dubbi frequenti
«Se appoggio la scatola sul lato piccolo, l’attrito diminuisce?» No: la forza premente è la stessa. La superficie minore è premuta di più, e i due effetti si compensano.

«Un vettore negativo è più piccolo?» Il segno indica solo il **verso**. Il modulo è sempre positivo.

«Posso sommare una forza e una velocità?» Mai: solo grandezze dello stesso tipo.

## Controllo finale
1. Due forze da 10 N hanno risultante 10 N. Che angolo formano? (Disegna un triangolo equilatero: 120°.)
2. Una molla da 200 N/m si allunga di 4 cm. Quale massa le è appesa? (8 N, circa 0,82 kg.)
3. Perché il ghiaccio è scivoloso ma una lastra bagnata su un’altra può incollarsi? Cerca una spiegazione che non sia l’attrito della legge sopra.
