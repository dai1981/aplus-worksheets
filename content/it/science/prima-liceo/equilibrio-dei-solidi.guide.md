## La gru di cantiere
Il braccio di una gru solleva carichi a trenta metri dalla torre. Dall’altra parte, a dieci metri, ci sono blocchi di cemento. Perché così pesanti? Perché conta quanto **lontano** si trova un peso, non solo quanto è grande.

## Il punto materiale: basta la somma
Se le dimensioni non contano, l’equilibrio chiede una cosa sola: risultante **nulla**. Un lampadario di 30 N è fermo perché il cavo tira verso l’alto con 30 N. Quella forza è una **reazione vincolare**: si adatta da sola, fino alla rottura.

## Il piano inclinato, dimostrato
!draw 330 180 ; p T 30,155 300,155 300,55 ; r 156 78 34 26 M 2 -20 ; > 173,92 173,150 R ; t 160 134 "P" 14 R ; > 173,92 128,109 B ; > 173,92 192,142 N ; ~ 128,109 173,150 K 1.5 ; ~ 192,142 173,150 K 1.5 ; t 112 100 "P∥" 14 B ; t 212 134 "P⊥" 14 N ; t 314 108 "h" 15 ; t 160 172 "b" 14 ; t 78 146 "α" 14 ; t 220 62 "l" 15 | Il peso si scompone in due: una parte lungo il piano, una perpendicolare.

Il triangolo delle forze (rosso, blu, marrone) è **simile** al triangolo del piano: entrambi sono rettangoli e hanno lo stesso angolo α. Quindi i lati corrispondenti sono in proporzione:

P∥ : P = h : l

da cui P∥ = P · h : l. Poiché h : l = sen α, si scrive anche P∥ = P · sen α. Allo stesso modo P⊥ = P · cos α, ed è questa la forza premente che entra nell’attrito.

::: Resta fermo?
? Un libro sta su un piano alto 30 cm e lungo 100 cm. Con quale coefficiente di attrito statico resta fermo?
b = √(100² − 30²), circa 95,4 cm
Deve essere P · 0,3 ≤ μₛ · P · 0,954
Il peso si semplifica: μₛ ≥ 0,3 : 0,954
= Circa 0,31. Il risultato non dipende dalla massa del libro.
:::

## Il corpo rigido: serve anche il momento
Due forze uguali e opposte ai bordi di un volante hanno risultante zero, eppure il volante gira. Ecco la seconda condizione: la somma dei **momenti** deve essere nulla.

M = F · b

b è il **braccio**: la distanza dal punto di rotazione alla **retta** della forza, misurata in perpendicolare. Se tiri la porta verso i cardini, b = 0 e non succede niente.

::: Due imbianchini
? Una tavola omogenea lunga 4 m pesa 200 N ed è appoggiata alle estremità A e B. Un imbianchino di 700 N è a 1 m da A. Quanto reggono i due appoggi?
Momenti rispetto ad A: 700 · 1 + 200 · 2 = 1100 N·m
Questi li equilibra B: RB · 4 = 1100, quindi RB = 275 N
Somma delle forze: RA = 900 − 275 = 625 N
= 625 N in A e 275 N in B.
:::

Il trucco: scegliere come centro un punto dove agisce una forza **sconosciuta**. Il suo momento sparisce dai conti.

## Baricentro e stabilità
| Tipo | Se lo sposti un po’ | Baricentro |
| stabile | torna | sale |
| instabile | si allontana | scende |
| indifferente | resta lì | alla stessa quota |

Un corpo appoggiato cade quando la verticale del baricentro esce dalla base. Ecco perché in autobus si allargano le gambe e i bagagli pesanti vanno in basso.

## Dove si sbaglia
- Usare la lunghezza della leva come braccio anche quando la forza è **obliqua**. Se spingi a 30°, il braccio si dimezza.
- Dimenticare il peso della tavola: agisce nel suo baricentro.
- Scambiare seno e coseno sul piano inclinato. Verifica: se il piano è orizzontale (α = 0) la forza parallela deve essere **zero**, quindi ci vuole il seno.

## Progetto
Costruisci un *mobile* alla Calder con stecche, fili e cartoncini. Calcola prima dove appendere ogni stecca (non al centro!), poi verifica. Quanto è lontana la misura dal calcolo?
