## Variabili: etichette, non scatole piene

`eta = 15` attacca l’etichetta eta al valore 15. L’istruzione `eta = eta + 1` **non è un’equazione**: prima calcola il lato destro, 16, poi sposta l’etichetta.

```py
prezzo = 8
pezzi = 3
totale = prezzo * pezzi
prezzo = 10
print(totale)
---
24
```

Molti si aspettano 30. Ma totale è stato calcolato quando il prezzo era 8 e nessuno lo ha ricalcolato. Python non è un foglio elettronico.

## Quattro tipi per cominciare

| Tipo | Esempio | Serve per |
| int | 42 | contare |
| float | 3.75 | misurare |
| str | "Bari" | scrivere |
| bool | True | decidere |

I decimali si scrivono con il **punto**. Con la virgola, 3,75 sarebbe una coppia di numeri.

```py
print(7 / 2, 7 // 2, 7 % 2)
print("7" * 2, 7 * 2)
---
3.5 3 1
77 14
```

La seconda riga spiega molti misteri: moltiplicare una stringa la ripete.

## Leggere un numero

Tutto ciò che arriva dalla tastiera è testo, anche se sembra un numero.

```py
# input: 14
eta = int(input("Quanti anni hai? "))
print("Tra dieci anni:", eta + 10)
---
Tra dieci anni: 24
```

Dentro c’è input, fuori c’è int: si legge da dentro verso fuori, come in matematica con le parentesi.

## Decidere con if

L’indentazione dice quali righe dipendono dalla condizione. Quattro spazi, sempre gli stessi.

```py
gradi = 38.2
if gradi >= 38:
    print("febbre")
elif gradi >= 37:
    print("un po' di febbre")
else:
    print("tutto bene")
---
febbre
```

Python prova le condizioni dall’alto e si ferma alla **prima** vera. Se metti in cima `gradi >= 37`, anche chi ha 39 leggerà «un po’ di febbre». L’ordine va dal caso più stretto al più largo.

::: Il resto al distributore
? Un distributore deve restituire 87 centesimi con monete da 20, 5 e 1. Quante per tipo?
87 // 20 dà 4 e 87 % 20 dà 7: ne restano 7
7 // 5 dà 1 e 7 % 5 dà 2: ne restano 2
2 monete da un centesimo
= 4 da 20, 1 da 5, 2 da 1
:::

`//` risponde a «quanti ce ne stanno?», `%` a «che cosa avanza?». Insieme servono anche per ore e minuti: 200 minuti sono 200 // 60 ore e 200 % 60 minuti.

## Leggere gli errori senza paura

L’ultima riga del messaggio dice il tipo, la penultima indica il punto.

| Messaggio | Di solito vuol dire |
| SyntaxError | mancano : o una parentesi |
| IndentationError | spazi sbagliati |
| NameError | nome scritto male o mai creato |
| TypeError | testo e numeri mescolati |
| ValueError | int("ciao") |

Se il programma gira ma il risultato è sbagliato, Python non può aiutarti: aggiungi un `print` a metà e guarda le variabili.

## Scrivere perché altri leggano

`a = b * c` funziona, `area = base * altezza` si capisce. Scegli nomi chiari, lascia una riga vuota tra le parti e commenta il **perché**, non l’ovvio.

## La tua calcolatrice utile

Scrivi un programma che chieda i chilometri e i litri di carburante e stampi i chilometri con un litro, arrotondati con `round(x, 1)`. Aggiungi un `if`: se i litri sono 0, stampa un avviso invece di dividere. Collauda con tre casi: uno facile da fare a mente, uno con decimali e uno con lo zero.
