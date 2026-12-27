## Riconoscere uno schema
«Notevole» vuol dire che vale la pena ricordarlo. Non perché il prodotto non si possa fare termine per termine, ma perché poi dovrai leggerlo **al contrario**, e lì la distributiva non aiuta.
A e B non sono lettere: sono **scatole**. In (3x² − 2y)² la prima scatola contiene 3x², la seconda −2y.
## Il doppio prodotto si costruisce, non si indovina
| Quadrato | Primo² | Doppio prodotto | Secondo² |
| (x + 5)² | x² | 10x | 25 |
| (4x − 3y)² | 16x² | −24xy | 9y² |
| (−a − 2)² | a² | 4a | 4 |
L’ultima riga sorprende: due segni meno danno tutto positivo. Infatti (−a − 2)² = (a + 2)².
## Trinomio al quadrato
!draw 300 170 ; r 60 10 70 70 #b9d8f0 ; r 130 10 45 70 #cfe6d8 ; r 175 10 30 70 #f3d4e4 ; r 60 80 70 45 #cfe6d8 ; r 130 80 45 45 #f7e2ae ; r 175 80 30 45 #fff ; r 60 125 70 30 #f3d4e4 ; r 130 125 45 30 #fff ; r 175 125 30 30 #e4dcf5 ; t 95 50 "A²" 15 K ; t 152 50 "AB" 13 K ; t 190 50 "AC" 12 K ; t 95 107 "AB" 13 K ; t 152 107 "B²" 14 K ; t 190 107 "BC" 12 K ; t 95 145 "AC" 12 K ; t 152 145 "BC" 12 K ; t 190 145 "C²" 12 K | Tre quadrati e tre coppie di rettangoli uguali.
Nove pezzi: A², B², C², due AB, due AC, due BC. Se nel tuo sviluppo ne mancano, sai quali cercare.
## Il cubo e il triangolo di Tartaglia
!cells _ _ 1 _ _ / _ 1 _ 1 _ / 1 _ 2 _ 1 noidx | Ogni numero è la somma dei due sopra di lui. Poi: 1 3 3 1 e 1 4 6 4 1.
Nella riga n ci sono i coefficienti di (A + B)ⁿ. Gli esponenti di A scendono, quelli di B salgono, la somma è sempre n. Con (A − B)ⁿ i segni si alternano.
(2x − 1)³: scatole 2x e −1. 8x³ + 3 · 4x² · (−1) + 3 · 2x · 1 − 1 = 8x³ − 12x² + 6x − 1.
Tartaglia era il soprannome di Niccolò Fontana, bresciano; il triangolo però era noto in Cina e in Persia secoli prima.
## Somma per differenza, travestita
(x + y + 3)(x + y − 3): la prima scatola è x + y. Risultato (x + y)² − 9. E (a − b)(−a − b)? La parte che **non** cambia segno è −b, quella che cambia è a: (−b)² − a² = b² − a².
::: Espressione
? (2x − 1)² − (2x + 3)(2x − 3)
4x² − 4x + 1 − (4x² − 9)
4x² − 4x + 1 − 4x² + 9
= −4x + 10
:::
## Calcolo mentale
74 · 66 = 70² − 4² = 4884. 99³? (100 − 1)³ = 1 000 000 − 30 000 + 300 − 1 = 970 299. Un numero che finisce con 5: 85² = 8 · 9 = 72, poi 25: 7225. Sai spiegare perché con (10n + 5)²?
## Prova: la differenza di due quadrati
Quali numeri interi si scrivono come differenza di due quadrati? 7 = 16 − 9, 12 = 16 − 4. Prova con 6. Usa (a + b)(a − b) per capire quali numeri non ci riescono.
