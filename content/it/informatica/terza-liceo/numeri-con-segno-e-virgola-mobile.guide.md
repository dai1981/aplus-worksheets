## Un contachilometri che torna indietro

Un vecchio contachilometri a tre cifre segna 000. Se la ruota gira all’indietro di uno, compare 999. In un certo senso 999 «è» −1: infatti 999 + 1 riporta a 000. Il complemento a 2 è questa idea in binario.

## Il primo bit ha peso negativo

Ecco il modo più rapido per **leggere** un numero con segno: i pesi sono i soliti, ma il primo è negativo.

!cells noidx peso: −128 64 32 16 8 4 2 1 / bit: 1* 0 1 0 0 1 1 0 | −128 + 32 + 4 + 2 = −90

Nessuna inversione, nessun «più uno». Se il primo bit è 0, il numero è positivo e si legge come sempre.

## Scorciatoia per cambiare segno

Da destra, copia tutto fino al primo 1 **compreso**; poi inverti il resto. Per 52, cioè 00110100: copio 100 e inverto 00110, ottengo 11001100. Controllo con i pesi: −128 + 64 + 8 + 4 = −52.

## Perché non mettere solo un bit di segno?

Con «primo bit = segno» ci sarebbero due zeri, +0 e −0, e per sommare un positivo e un negativo servirebbe un circuito diverso. In complemento a 2 lo zero è uno solo e **la sottrazione è un’addizione**.

::: 25 − 40 con otto bit
? Calcola 25 − 40 usando solo una somma.
25 è 00011001; 40 è 00101000, quindi −40 è 11011000.
Sommo in colonna: 11110001.
Lo leggo: −128 + 64 + 32 + 16 + 1
= −15
:::

## Overflow: due positivi che danno un negativo

Con 8 bit, 100 + 50 dà 10010110, che si legge −106. Come accorgersene? Se due addendi hanno lo **stesso segno** e il risultato ha segno opposto, c’è overflow. Con segni diversi non può accadere. Il riporto che esce a sinistra, invece, da solo non è un errore: nella somma di prima può capitare e si ignora.

Non è un caso teorico: nel 1996 il razzo Ariane 5 andò perduto dopo circa 40 secondi di volo anche per la conversione di un numero troppo grande in un intero a 16 bit.

## Virgola mobile: la notazione scientifica in binario

In fisica scrivi 6,02 · 10²³: cifre significative ed esponente. Il computer fa lo stesso in base 2. Prendiamo 6,5.

1. In binario: 110,1 (4 + 2 + 0,5).
2. Sposto la virgola dopo il primo 1: 1,101 · 2².
3. L’1 davanti c’è sempre, quindi non si memorizza.
4. Si salvano segno 0, esponente 2 più uno spostamento fisso, mantissa 101000…

Con 32 bit si usano 1 bit per il segno, 8 per l’esponente, 23 per la mantissa: circa 7 cifre decimali affidabili. Con 64 bit sono circa 15 o 16.

## Un decimo che non esiste

In base dieci un terzo non finisce mai: 0,333… In base due non finisce mai **un decimo**: 0,000110011001100…

```py
print(0.1 + 0.2 == 0.3)
print(abs(0.1 + 0.2 - 0.3) < 1e-9)
print(0.5 + 0.25 == 0.75)
---
False
True
True
```

La terza riga funziona perché 0,5 e 0,25 sono potenze di 2: si scrivono esattamente. Per il denaro si evita il problema contando in **centesimi interi**.

## Quando il piccolo sparisce

```py
print(1e16 + 1 == 1e16)
---
True
```

Con 16 cifre a disposizione, quell’1 cade fuori dalla mantissa. Per lo stesso motivo, sommando una lunga lista conviene partire dai numeri più piccoli.

## Il tuo contachilometri

Con cinque bit scrivi tutte le 32 combinazioni in cerchio, come le ore di un orologio, e accanto a ognuna il valore con segno. Trova i due punti speciali: dove −1 incontra 0 e dove il massimo, 15, incontra −16. Il secondo è il confine dell’overflow. Poi usa il cerchio per calcolare 9 + 10 contando i passi: dove arrivi?
