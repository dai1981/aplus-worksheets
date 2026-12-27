## Perché la matematica del liceo comincia da qui
Al liceo cambia la domanda: non più soltanto «quanto fa?», ma «come fai a esserne sicuro?». Per rispondere servono un linguaggio senza ambiguità (gli insiemi) e regole per ragionare (la logica). Le ritroverai in ogni capitolo, dalle disequazioni alla probabilità.
## Due mondi che si rispecchiano
| Insiemi | Logica | In parole |
| x ∈ A ∩ B | p ∧ q | tutte e due |
| x ∈ A ∪ B | p ∨ q | almeno una |
| x ∈ complementare di A | ¬p | non |
| A ⊆ B | p → q | se… allora |
Ogni proprietà dell’una si traduce nell’altra. De Morgan sugli insiemi: il complementare dell’unione è l’intersezione dei complementari. «Non (tè o caffè)» vuol dire «niente tè **e** niente caffè».
## L’implicazione, quella strana
«Se piove, prendo l’ombrello.» In quale caso ho mentito? Solo se piove e non ho l’ombrello. Se non piove, non ho promesso niente: la frase resta vera.
!cells p: V V F F / q: V F V F / p→q: V* F! V* V* noidx | Una sola colonna falsa: premessa vera, conclusione falsa.
Da p → q nascono tre frasi:
- **inversa** q → p: può essere falsa. «Se ho l’ombrello, piove»? No.
- **contraria** ¬p → ¬q: può essere falsa.
- **contronominale** ¬q → ¬p: sempre equivalente. «Se non ho l’ombrello, non piove.»
Le dimostrazioni **per assurdo** usano proprio l’ultima idea.
## Negare i quantificatori
Il contrario di «tutti gli studenti hanno il libro» non è «nessuno ce l’ha». Basta **uno** senza. Il contrario di «esiste un numero primo pari» è «tutti i numeri primi sono dispari» (ed è falso: c’è il 2).
Quindi: per smentire un «per ogni» basta un controesempio. Per dimostrarlo non basta nessun numero di esempi.
## Quanti sottoinsiemi?
Per ogni elemento decidi: dentro o fuori. Due scelte, n volte: 2ⁿ. L’insieme di **tutti** i sottoinsiemi si chiama insieme delle parti e contiene sempre ∅ e l’insieme stesso.
::: Necessaria o sufficiente?
? «Essere divisibile per 6» rispetto a «essere pari» è una condizione necessaria o sufficiente?
Se è divisibile per 6, è pari: basta.
Ma 8 è pari e non è divisibile per 6: non è indispensabile.
= sufficiente, non necessaria
:::
Trucco: in p → q, p è sufficiente per q, q è necessaria per p.
## Il paradosso del barbiere
In un paese il barbiere rade tutti e soli quelli che non si radono da soli. Chi rade il barbiere? Qualunque risposta si contraddice. All’inizio del Novecento Russell usò un ragionamento simile per mostrare che non ogni frase descrive un insieme.
## Prova: cavalieri e furfanti
Su un’isola i cavalieri dicono sempre il vero, i furfanti sempre il falso. A dice: «Almeno uno tra me e B è un furfante». Che cosa sono A e B? Scrivi il ragionamento con p, q e una tavola di verità.
