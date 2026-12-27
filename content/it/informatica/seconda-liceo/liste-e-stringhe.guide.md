## I numeri stanno tra le caselle

Per capire lo slicing, immagina gli indici come tagli di forbice **tra** gli elementi.

!cells F I R E N Z E | Le lettere di FIRENZE con il loro indice.

`s[2:5]` taglia prima dell’indice 2 e prima dell’indice 5: resta «REN». I caratteri sono 5 − 2 = 3.

```py
s = "FIRENZE"
print(s[2:5], s[:3], s[4:], s[-2:])
print(s[::-1])
---
REN FIR NZE ZE
EZNERIF
```

- Se manca il primo numero, si parte dall’inizio.
- Se manca il secondo, si arriva alla fine.
- Il terzo numero è il passo: −1 legge al contrario.

## Lista o stringa? La differenza che conta

Una lista si può cambiare, una stringa no.

```py
turni = ["Ada", "Leo", "Sara"]
turni[1] = "Nina"
turni.append("Ivo")
nome = "gatto"
nome = nome.replace("g", "m")
print(turni, nome)
---
['Ada', 'Nina', 'Sara', 'Ivo'] matto
```

`nome.replace(...)` non modifica la stringa: ne crea una nuova. Se non la riassegni, il risultato va perso. È l’errore che fa dire «replace non funziona».

## Due nomi per la stessa lista

```py
a = [1, 2, 3]
b = a
c = a[:]
b.append(4)
print(a, c)
---
[1, 2, 3, 4] [1, 2, 3]
```

`b = a` non copia: mette una seconda etichetta sulla stessa lista. `a[:]` invece crea una copia vera. Se una lista «cambia da sola», cerca un’assegnazione di questo tipo.

## Scorrere: valori o posizioni?

| Mi serve | Scrivo |
| solo il valore | for x in t |
| anche la posizione | for i in range(len(t)) |
| tutti e due | for i, x in enumerate(t) |

Per confrontare vicini servono le posizioni. Quanti giorni la temperatura è salita?

```py
t = [12, 15, 14, 18, 21]
salite = 0
for i in range(1, len(t)):
    if t[i] > t[i - 1]:
        salite = salite + 1
print(salite)
---
3
```

Si parte da 1, perché il giorno 0 non ha un ieri. Se partissi da 0, `t[-1]` non darebbe errore: prenderebbe l’**ultimo** elemento, e il conto sarebbe sbagliato in silenzio.

## Filtrare in una riga

Una lista si può costruire con una comprensione.

```py
voti = [5, 8, 6, 4, 9]
buoni = [v for v in voti if v >= 6]
print(buoni, len(buoni))
---
[8, 6, 9] 3
```

Si legge quasi come in italiano: «v, per ogni v in voti, se v è almeno 6».

## Spezzare e ricucire

`split` trasforma una frase in una lista di parole, `join` fa il contrario.

```py
frase = "nel mezzo del cammin"
parole = frase.split()
print(len(parole), "-".join(parole))
---
4 nel-mezzo-del-cammin
```

::: Il codice della biblioteca
? Ogni libro ha un codice come «LET-0427-B». Come si ottiene il numero 427?
Spezzo sui trattini: «LET», «0427», «B».
Prendo il pezzo di indice 1.
Lo trasformo in numero con int: lo zero iniziale sparisce.
= int(codice.split("-")[1])
:::

## Un errore che insegna

`IndexError: list index out of range` significa: hai chiesto una casella che non c’è. In una lista di 5 elementi l’ultimo indice è 4. Quasi sempre il colpevole è un `<=` al posto di `<` oppure un `i + 1` all’ultimo giro.

## Cacciatore di palindromi

Una parola è palindroma se si legge uguale al contrario: «anna», «ossesso». Scrivi un programma che la riconosca con un solo confronto. Poi rendilo più furbo: deve accettare anche «I topi non avevano nipoti», quindi togli gli spazi con replace e porta tutto in minuscolo con lower. Quanti palindromi riesci a trovare tra le date del 2030, scritte come GGMMAAAA?
