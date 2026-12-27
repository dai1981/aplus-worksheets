## Un’espressione si smonta, non si attacca
Prima di scrivere, individua l’**ultima** operazione che farai. In (12 + 8) × 3 − 40 : 5 l’ultima è la sottrazione: tutto il resto sono due blocchi, (12 + 8) × 3 e 40 : 5. Così l’espressione si divide in due espressioni piccole.
!tree −(×(+(12,8),3),:(40,5)) | In cima l’ultima operazione, in fondo i numeri.
20 × 3 = 60, 40 : 5 = 8, 60 − 8 = 52.
## La precedenza in una tabella
| Livello | Che cosa | A parità di livello |
| 1 | parentesi, dalle più interne | da sinistra |
| 2 | potenze | — |
| 3 | × e : | da sinistra |
| 4 | + e − | da sinistra |
Attenzione al livello 3: 48 : 6 × 2 fa 16, non 4. La moltiplicazione **non** passa davanti alla divisione.
## Potenze e parentesi
3 + 2² = 7, (3 + 2)² = 25. 2 × 5² = 50, (2 × 5)² = 100. L’esponente si riferisce solo a quello che ha subito a sinistra: un numero o una parentesi intera.
## Scrivere bene fa metà del lavoro
::: Una graffa completa
? &#123;[(7 − 2)² − 3 × 6] × 2 + 1&#125; : 5
Tonda: &#123;[5² − 3 × 6] × 2 + 1&#125; : 5
Potenza e prodotto nella quadra: &#123;[25 − 18] × 2 + 1&#125; : 5
Quadra: &#123;7 × 2 + 1&#125; : 5
Graffa: 15 : 5
= 3
:::
A ogni riga ricopia **tutto** quello che non hai ancora toccato. Gli errori di copiatura sono più frequenti di quelli di calcolo.
## Dalla frase ai simboli
| Frase | Espressione |
| la somma tra il doppio di 7 e 5 | 2 × 7 + 5 |
| il doppio della somma tra 7 e 5 | 2 × (7 + 5) |
| il quadrato della differenza tra 9 e 4 | (9 − 4)² |
| la differenza dei quadrati di 9 e 4 | 9² − 4² |
La prima parola importante della frase («somma», «doppio», «quadrato») è l’operazione che si fa per **ultima**.
## Raccogliere, quando conviene
37 giornali al mattino e 24 al pomeriggio per 6 giorni: (37 + 24) × 6 oppure 37 × 6 + 24 × 6. Stesso valore, 366. La prima ha un calcolo in meno.
## Controllo
Rifai il calcolo partendo dalla fine: il risultato 3, moltiplicato per 5, fa 15; meno 1, 14; diviso 2, 7. Se torni ai numeri di mezzo, l’espressione è giusta.
## Prova: una parentesi per ogni risultato
Con 8 − 4 : 2 + 1 metti le parentesi in posti diversi. Quali risultati riesci a ottenere? Il più grande che trovi qual è?
