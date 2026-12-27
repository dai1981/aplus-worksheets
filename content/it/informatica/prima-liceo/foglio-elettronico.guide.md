## Il preventivo della gita

La classe va due giorni a Matera. Il pullman costa 960 € in tutto, l’ostello 38 € a testa, il museo 5 €. Quanto paga ognuno? Dipende da quanti vengono, e il numero cambia ogni giorno. Con la calcolatrice si ricomincia da capo; con un foglio elettronico cambi **una cella**.

| | A | B |
| 1 | partecipanti | 24 |
| 2 | pullman | 960 |
| 3 | ostello | 38 |
| 4 | museo | 5 |
| 5 | quota | =B2/B1+B3+B4 |

La quota è 83 €. Se i partecipanti diventano 20, sale a 91 €. Nessuno ha riscritto la formula.

Regola d’oro: **i dati nelle celle, mai dentro le formule**. Se scrivi =960/24+38+5 hai buttato via il vantaggio.

## La formula vede posizioni, non numeri

Quando copi, il foglio non copia «A1» ma «la cella due posti a sinistra». Per questo i riferimenti si spostano. A volte va benissimo, a volte no.

::: Prezzi con l’IVA
? In B2:B5 ci sono quattro prezzi, in E1 l’aliquota 22%. Scrivi in C2 una formula da copiare fino a C5.
Il prezzo deve cambiare a ogni riga: B2, relativo.
L’aliquota è sempre la stessa: $E$1, bloccata.
= =B2*(1+$E$1)
:::

Senza i dollari, in C3 il foglio cercherebbe E2, che è vuota: vale zero e il prezzo resta senza IVA. Nessun messaggio di errore, solo un risultato sbagliato. Sono gli errori più pericolosi.

## Bloccare solo metà

Per una tavola pitagorica servono i riferimenti **misti**. I numeri da 1 a 10 stanno nella riga 1 e nella colonna A.

- $A2: la colonna è ferma, la riga si muove.
- B$1: la riga è ferma, la colonna si muove.

In B2 basta =$A2*B$1. Copiala in tutto il quadrato: cento risultati con una sola formula.

## SE: una formula che decide

SE vuole tre pezzi: condizione; valore se è vera; valore se è falsa.

`=SE(B2>=6;"sufficiente";"da recuperare")`

Il testo va tra virgolette. In italiano i pezzi si separano con il **punto e virgola**, perché la virgola serve ai decimali.

Per contare quanti hanno la sufficienza: `=CONTA.SE(B2:B25;">=6")`.

## La media che inganna

Cinque fratelli mettono da parte 10, 12, 11, 9 e 108 euro. La MEDIA dice 30, ma nessuno è vicino a 30. La MEDIANA dice 11: racconta meglio il gruppo. Prima di fidarti di una media, guarda i dati.

Attento anche alle celle vuote: MEDIA le ignora, mentre uno zero lo conta. «Assente» e «zero» non sono la stessa cosa.

## Quale grafico racconta la storia?

| Voglio mostrare | Grafico |
| come cambia nel tempo | a linee |
| chi ha di più e chi meno | a colonne |
| le parti di un totale | a torta, con poche fette |
| se due grandezze sono legate | a dispersione |

Trucco da smascherare: se l’asse verticale non parte da zero, una differenza minima sembra enorme.

!graph 20 100 Lunedì:96 Martedì:98 Mercoledì:97 | Con l’asse da zero si vede che i tre giorni sono quasi uguali.

## I messaggi di errore aiutano

- #DIV/0! : dividi per una cella vuota o per zero.
- #NOME? : hai scritto male una funzione, per esempio SOMA.
- #VALORE! : c’è del testo dove serve un numero.
- ##### : non è un errore, la colonna è stretta.

## Il tuo bilancio di un mese

Crea quattro colonne: data, spesa, categoria, importo. Inserisci almeno dodici righe inventate. Calcola il totale, la spesa più alta e, con SOMMA.SE, il totale di una categoria. Poi scegli il grafico adatto e scrivi una frase che dica che cosa mostra. Infine cambia un importo e controlla che **tutto** si aggiorni.
