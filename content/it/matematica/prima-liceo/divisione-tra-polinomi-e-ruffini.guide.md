## Come la divisione delle elementari
17 : 5 fa 3 con resto 2, perché 17 = 5 · 3 + 2 e 2 < 5. Con i polinomi: A = B · Q + R, e il **grado** di R è minore del grado di B. Dividendo per x − a, di primo grado, il resto è un numero.
## La divisione lunga
A: 2x³ − 3x² + 5, B: x² + 1. Scrivi A completo: 2x³ − 3x² + 0x + 5. 2x³ : x² = 2x. Togli 2x³ + 2x. Resta −3x² − 2x + 5. −3x² : x² = −3. Togli −3x² − 3. Resta −2x + 8: grado 1, minore di 2. Fine.
Q = 2x − 3, R = −2x + 8.
## Ruffini: la tabella
Divido x³ − 7x + 6 per x − 2. Coefficienti 1, **0**, −7, 6. Numero a sinistra: 2 (il valore che annulla x − 2).
!cells _ 1 0 −7 6 / 2* _ 2 4 −6 / _ 1 2 −3 0* noidx | Abbasso 1. Poi: moltiplico per 2, sommo in colonna, ripeto.
Quoziente x² + 2x − 3 (un grado in meno), resto 0.
## Dove si sbaglia
| Errore | Rimedio |
| manca un coefficiente | scrivi lo 0 per ogni grado assente |
| segno di a | per x + 3 si usa −3 |
| grado del quoziente | parte sempre da un grado in meno |
| divisore 2x − 1 | usa a = {1/2}, poi dividi il quoziente per 2 |
## Il teorema del resto, dimostrato in due righe
P(x) = (x − a) · Q(x) + R. Questa uguaglianza vale per ogni x, quindi anche per x = a: P(a) = 0 · Q(a) + R = R. Fine.
Così sai il resto **senza dividere**. E se P(a) = 0, allora x − a è un fattore.
## Cercare le radici
Se a è una radice intera e i coefficienti sono interi, a divide il termine noto. Per x³ + x² + x + 10 bastano ±1, ±2, ±5, ±10. Con coefficienti tutti positivi, inutile provare i numeri positivi: la somma non può essere 0. Provo −2: −8 + 4 − 2 + 10 = 4, no. Nessuna radice intera.
::: Scomposizione completa
? x³ − 2x² − 5x + 6
P(1) = 1 − 2 − 5 + 6 = 0
Ruffini con 1: 1, −1, −6, resto 0
x² − x − 6 = (x − 3)(x + 2)
= (x − 1)(x − 3)(x + 2)
:::
Scorciatoia: se la somma dei coefficienti è 0, allora 1 è una radice.
## Con un parametro
«Trova k perché x³ + kx − 4 sia divisibile per x − 2.» Non dividere: imponi P(2) = 0. 8 + 2k − 4 = 0, k = −2.
## xⁿ − aⁿ
È sempre divisibile per x − a, perché sostituendo a si ottiene 0. xⁿ + aⁿ è divisibile per x + a solo se n è dispari. Ritrovi le formule dei cubi, e capisci perché x² + 4 non si scompone.
## Prova: Ruffini come calcolatrice
Per calcolare P(7) con P(x) = 3x³ − 20x² + 5x − 1 usa la tabella di Ruffini con 7. Quante moltiplicazioni fai? E sostituendo direttamente? I computer usano proprio questo metodo.
