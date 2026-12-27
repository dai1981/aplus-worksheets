## Il guardaroba del teatro

Consegni il cappotto e ricevi il numero 58. All’uscita nessuno prova tutti i cappotti: con 58 si va dritti al gancio. Il **dizionario** fa così: dalla chiave al valore, senza scorrere.

## Contare con un dizionario

È l’uso che incontrerai più spesso.

```py
testo = "banana"
conta = {}
for c in testo:
    conta[c] = conta.get(c, 0) + 1
print(conta)
print(max(conta, key=conta.get))
---
{'b': 1, 'a': 3, 'n': 2}
a
```

Leggi con calma la quarta riga: «prendi quello che c’era, o 0 se non c’era niente, e aggiungi 1». Senza `get`, la prima b darebbe KeyError.

## Scorrere chiavi, valori o coppie

```py
prezzi = {"pane": 3.2, "latte": 1.6, "uova": 2.9}
for nome, p in prezzi.items():
    if p < 3:
        print(nome, p)
print(sum(prezzi.values()) < 8, "sale" in prezzi)
---
latte 1.6
uova 2.9
True False
```

`in` cerca tra le **chiavi**, non tra i valori. E una chiave c’è una volta sola: se scrivi `prezzi["pane"] = 3.5`, il vecchio prezzo sparisce.

## Quale contenitore scelgo?

| Contenitore | Caratteristica | Lo uso per |
| lista [ ] | ordine, si modifica | la coda dei brani |
| tupla ( ) | ordine, non si modifica | una data, un punto |
| set | niente doppioni | gli invitati diversi |
| dizionario | chiave e valore | la rubrica |

Una tupla può essere chiave, una lista no. Così una mappa può avere chiavi come `(3, 5)`: la casella di riga 3 e colonna 5.

## Le tuple si spacchettano

```py
a, b = 7, 2
a, b = b, a
print(a, b)
quoziente, resto = divmod(50, 8)
print(quoziente, resto)
---
2 7
6 2
```

Lo scambio funziona perché Python prima costruisce tutta la tupla di destra, poi la distribuisce.

## Matrici: prima la riga, poi la colonna

Tre alunni, quattro verifiche.

!cells noidx riga_0: 7 6 8 7 / riga_1: 5 9* 6 6 / riga_2: 8 8 9 7 | m[1][1] è il 9 evidenziato: riga 1, colonna 1.

```py
m = [[7, 6, 8, 7], [5, 9, 6, 6], [8, 8, 9, 7]]
print([sum(r) / 4 for r in m])
col = 2
print(sum(m[i][col] for i in range(3)))
---
[7.0, 6.5, 8.0]
23
```

Per una riga la riga resta ferma; per una colonna resta ferma la colonna e si muove i.

::: La diagonale
? Data una matrice quadrata n × n, quali condizioni individuano le due diagonali?
Principale: riga e colonna sono uguali, i == j.
Secondaria: quando i sale, j scende; la loro somma è sempre la stessa.
Nell’angolo in alto a destra i = 0 e j = n − 1.
= i == j e i + j == n - 1
:::

## La trappola delle righe gemelle

```py
sbagliata = [[0] * 3] * 2
sbagliata[0][0] = 9
giusta = [[0] * 3 for r in range(2)]
giusta[0][0] = 9
print(sbagliata, giusta)
---
[[9, 0, 0], [9, 0, 0]] [[9, 0, 0], [0, 0, 0]]
```

`* 2` non crea due righe: ripete due volte la **stessa** riga. La comprensione ne costruisce ogni volta una nuova.

## Una matrice per giocare

Rappresenta il tris con una matrice 3 × 3 di spazi. Scrivi `vince(m, segno)`: controlla tre righe, tre colonne e due diagonali. Usa le condizioni della diagonale viste sopra. Poi crea un dizionario che conti le vittorie di X, di O e i pareggi in dieci partite. Prima di programmare, disegna una griglia vinta per ogni caso: saranno i tuoi collaudi.
