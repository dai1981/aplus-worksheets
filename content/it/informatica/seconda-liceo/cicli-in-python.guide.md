## Prima domanda: so quante volte?

Fai venti flessioni: sai già il numero, è un **for**. Mescola la polenta finché è densa: non lo sai, è un **while**. Decidere questo prima di scrivere evita metà degli errori.

## range in tre versioni

| Scrittura | Numeri prodotti |
| range(5) | 0, 1, 2, 3, 4 |
| range(3, 8) | 3, 4, 5, 6, 7 |
| range(10, 0, -3) | 10, 7, 4, 1 |

L’estremo finale è sempre escluso. C’è un vantaggio: `range(a, b)` produce esattamente b − a numeri, senza dover aggiungere 1.

## Il contatore e l’accumulatore

Due variabili, due mestieri. Una conta, l’altra somma.

```py
passi = [8200, 4100, 10300, 6900]
giorni = 0
totale = 0
for p in passi:
    totale = totale + p
    if p >= 7000:
        giorni = giorni + 1
print(giorni, totale)
---
2 29500
```

Tutte e due nascono **prima** del ciclo. Se scrivi `totale = 0` dentro, a ogni giro riparti da capo e alla fine resta solo 6900.

## Un while da seguire col dito

Una pallina cade da 80 cm e a ogni rimbalzo arriva a metà altezza. Quanti rimbalzi prima di scendere sotto 5 cm?

```py
h = 80
n = 0
while h >= 5:
    h = h / 2
    n = n + 1
print(n, h)
---
5 2.5
```

| Rimbalzo | h dopo |
| 1 | 40 |
| 2 | 20 |
| 3 | 10 |
| 4 | 5 |
| 5 | 2,5 |

Al quarto giro h vale proprio 5: la condizione `h >= 5` è ancora vera, quindi si continua. Con `h > 5` i rimbalzi sarebbero 4. Un simbolo, un risultato diverso.

## Quando il ciclo non finisce

```py norun
n = 10
while n != 0:
    n = n - 3
```

I valori sono 10, 7, 4, 1, −2, −5… Lo zero viene saltato e il programma gira per sempre. Meglio `while n > 0`: ferma il ciclo anche se si «scavalca» il traguardo. Se capita, premi Ctrl + C.

## Cicli annidati: l’orologio

La lancetta dei minuti fa un giro completo per ogni ora. Il ciclo interno è la lancetta veloce.

```py
for riga in range(1, 5):
    stelle = ""
    for k in range(riga):
        stelle = stelle + "*"
    print(stelle)
---
*
**
***
****
```

Qui il ciclo interno non fa sempre lo stesso numero di giri: 1, poi 2, 3 e 4. In tutto 10 stelle, la somma dei numeri da 1 a 4.

::: Indovina prima di eseguire
? Quante volte si ripete l’istruzione interna con for i in range(2, 6) e, dentro, for j in range(0, 10, 5)?
Il ciclo esterno usa 2, 3, 4, 5: quattro giri.
Il ciclo interno usa 0 e 5: due giri.
4 × 2 = 8
= 8 volte
:::

## Uscire prima: break

Cerchi il primo numero negativo in una lista lunghissima? Trovato quello, il resto non interessa: `break` interrompe subito il ciclo. In un ciclo annidato, però, interrompe **solo quello più interno**.

## Tabella di traccia: il metodo dei pigri furbi

Quando non capisci un risultato, non cambiare istruzioni a caso. Aggiungi una riga come `print(n, h)` dentro il ciclo e confronta l’uscita con la tua tabella. La prima riga diversa indica l’errore.

## Sfida: il gioco dei numeri che scendono

Parti da un intero positivo. Se è pari dividilo per 2, se è dispari moltiplicalo per 3 e aggiungi 1. Ripeti finché arrivi a 1. Con 6 ottieni 6, 3, 10, 5, 16, 8, 4, 2, 1. Scrivi il programma con un while e conta i passi per tutti i numeri da 2 a 30: quale fa il viaggio più lungo? Nessuno ha ancora dimostrato che si arrivi sempre a 1.
