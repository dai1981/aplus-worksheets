## Completare il quadrato, alla lettera
x² + 6x = 16. Disegna un quadrato di lato x e due strisce 3 per x.
!draw 300 170 ; r 60 15 90 90 #b9d8f0 ; r 150 15 40 90 #cfe6d8 ; r 60 105 90 40 #cfe6d8 ; r 150 105 40 40 #fff ; t 105 65 "x²" 18 K ; t 170 65 "3x" 14 K ; t 105 130 "3x" 14 K ; t 170 130 "9" 14 R ; t 105 162 "x" 14 K ; t 170 162 "3" 14 K | Manca l'angolo: un quadratino da 9.
Aggiungi 9 a destra e a sinistra: (x + 3)² = 25. Allora x + 3 = ±5: x = 2 ∨ x = −8. Al-Khwarizmi faceva proprio questo disegno, dodici secoli fa (ma scartava le soluzioni negative: un lato non può essere −8).
## La formula è questo procedimento
Ripeti con ax² + bx + c = 0: moltiplica per 4a, aggiungi b², trovi (2ax + b)² = b² − 4ac. Il secondo membro è il **discriminante** Δ. Un quadrato non può essere negativo: ecco perché con Δ < 0 non ci sono soluzioni reali.
## Prima di usare la formula, guarda
| Equazione | Strada |
| 3x² − 48 = 0 | pura: x² = 16, x = ±4 |
| 5x² + 20x = 0 | spuria: 5x(x + 4) = 0 |
| (x − 1)² = 9 | radice subito: x − 1 = ±3 |
| x² − 7x + 12 = 0 | somma e prodotto: 3 e 4 |
| 2x² + 3x − 1 = 0 | formula: Δ = 17 |
Usare la formula su 3x² − 48 funziona, ma è come aprire una porta aperta.
## Il significato di Δ sul grafico
!fn -1 5 -3 6 1 1 x^2-4*x+2 x^2-4*x+4 x^2-4*x+5 | Verde Δ > 0: due zeri. Arancio Δ = 0: tocca. Blu Δ < 0: nessun incontro.
## Relazioni tra radici e coefficienti
Somma −{b/a}, prodotto {c/a}. Servono per:
- controllare: 2x² − 2x − 40 = 0 dà −4 e 5: somma 1, prodotto −20. Giusto;
- costruire: radici 3 e −7, x² + 4x − 21 = 0;
- capire i segni senza risolvere: prodotto negativo, radici discordi.
::: Con il parametro
? Per quali k l’equazione x² − 6x + k = 0 ha due soluzioni coincidenti? E una soluzione uguale a 2?
Δ = 36 − 4k = 0: k = 9
Sostituisco x = 2: 4 − 12 + k = 0: k = 8
= 9; 8
:::
## Grado superiore, stessa idea
x⁴ − 5x² + 4 = 0: poni t = x². t = 1 o 4, quindi x = ±1 ∨ x = ±2. Se trovi t negativo, da lì non arriva nessuna x reale.
## Problemi: due soluzioni, quale tengo?
«Il prodotto di due naturali consecutivi è 380»: x² + x − 380 = 0, x = 19 o −20. I naturali escludono −20. Ma se il testo dicesse «interi», andrebbero bene tutte e due le coppie.
## Prova: il rettangolo d’oro
Trova x tale che un rettangolo 1 × x, tolto un quadrato 1 × 1, resti simile a quello di partenza. L’equazione è x² = x + 1. La soluzione positiva è un numero famoso: calcolalo con tre decimali.
