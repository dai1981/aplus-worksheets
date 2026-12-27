## Perché proprio due cifre?

Un circuito distingue bene due situazioni: corrente o niente corrente. Distinguere dieci livelli sarebbe possibile, ma un piccolo disturbo farebbe scambiare un 6 per un 7. Con due soli livelli gli errori sono rarissimi. Il binario non è una scelta elegante: è una scelta **robusta**.

## Pesare con cinque pesetti

Pensa a una bilancia con pesi da 16, 8, 4, 2 e 1 grammo, uno per tipo. Quali metti per 21 grammi?

!cells noidx peso: 16 8 4 2 1 / uso: 1* 0 1* 0 1* | 16 + 4 + 1 = 21, quindi 21 si scrive 10101.

Ogni numero ha **un solo modo** di essere pesato. Per questo ogni numero ha una sola scrittura binaria.

## Due strade per la stessa meta

**Strada A: togliere le potenze.** Per 45: ci sta il 32, resta 13; ci sta l’8, resta 5; ci sta il 4, resta 1; ci sta l’1. Dunque 101101.

**Strada B: dividere per 2.**

| Divisione | Quoziente | Resto |
| 45 : 2 | 22 | 1 |
| 22 : 2 | 11 | 0 |
| 11 : 2 | 5 | 1 |
| 5 : 2 | 2 | 1 |
| 2 : 2 | 1 | 0 |
| 1 : 2 | 0 | 1 |

Dal basso verso l’alto: 101101. Perché dal basso? Il primo resto dice se 45 è pari o dispari: è la cifra delle **unità**, cioè l’ultima a destra.

## Dal binario al decimale, senza potenze

C’è un trucco che si fa a mente. Parti da sinistra; a ogni cifra **raddoppia e aggiungi**.

Per 101101: 1 → 2 → 5 → 11 → 22 → 45. Prova tu con 11010: devi arrivare a 26.

## L’esadecimale è una scorciatoia

Leggere 11010110 è scomodo. Tagliamo in gruppi di quattro **partendo da destra**.

!cells noidx bit: 1101 0110 / valore: 13 6 / esadecimale: D* 6* | 1101 0110 diventa D6.

Funziona perché 16 è 2 alla quarta: quattro bit dicono esattamente i numeri da 0 a 15.

::: Un colore di una pagina web
? Il codice #FF8000 contiene tre byte: rosso, verde e blu. Quanto vale il verde?
Il verde è la coppia centrale: 80.
La cifra 8 vale otto volte 16.
8 × 16 + 0 = 128
= 128, cioè metà circa di 255: rosso pieno e mezzo verde danno arancione
:::

## Quanti bit servono?

Conta le possibilità, non i valori. Con 3 bit si hanno 8 combinazioni, dal 0 al 7. Per i 20 capoluoghi di regione servono 5 bit, perché 4 ne danno solo 16. Regola: cerca la prima potenza di 2 che **non è minore** del numero di cose.

L’errore più comune è dire che con 8 bit si arriva a 256. Le combinazioni sono 256, ma una è lo zero: il massimo è 255.

## Riconoscere al volo

- L’ultima cifra è 0? Il numero è pari.
- Aggiungi uno 0 in fondo? Il numero raddoppia.
- Tutti 1? È una potenza di 2 meno uno: 11111 vale 31.

## Contare fino a 31 con una mano

Assegna a pollice, indice, medio, anulare e mignolo i pesi 1, 2, 4, 8 e 16. Dito alzato: 1. Conta da 0 a 31 con una mano sola. Poi sfida un compagno: tu alzi le dita e lui dice il numero. Con due mani fin dove si arriva?
