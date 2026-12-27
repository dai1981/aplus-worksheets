## Indovina il numero

«Penso un numero tra 1 e 100. Ti dico solo se è più alto o più basso.» Chi prova 1, 2, 3… può metterci cento tentativi. Chi prova 50, poi 75 o 25, vince sempre entro sette. È la ricerca binaria, e l’hai già usata.

## Passo per passo su nove valori

Cerchiamo 31 in una lista ordinata.

!cells 4 9 12 18 23* 31 36 44 57 | Primo confronto: il centro è l’indice 4, valore 23.

31 è maggiore di 23: la metà sinistra si butta, **compreso il 23**. Restano gli indici da 5 a 8; il centro è (5 + 8) // 2, cioè 6.

!cells 4 9 12 18 23 31 36* 44 57 | Secondo confronto: 36 è troppo grande.

Resta solo l’indice 5: trovato al terzo confronto.

```py
def binaria(t, x):
    sx, dx = 0, len(t) - 1
    passi = 0
    while sx <= dx:
        m = (sx + dx) // 2
        passi = passi + 1
        if t[m] == x:
            return m, passi
        if t[m] < x:
            sx = m + 1
        else:
            dx = m - 1
    return -1, passi

t = [4, 9, 12, 18, 23, 31, 36, 44, 57]
print(binaria(t, 31), binaria(t, 40))
---
(5, 3) (-1, 3)
```

## Tre punti dove si sbaglia

- `sx < dx` al posto di `sx <= dx`: salta l’ultimo elemento rimasto.
- `sx = m` al posto di `m + 1`: con due elementi il ciclo può non finire più.
- Lista non ordinata: nessun errore, solo risposte false. È il caso peggiore.

## Quante volte si può dimezzare?

| Elementi | Sequenziale, caso peggiore | Binaria, caso peggiore |
| 15 | 15 | 4 |
| 1023 | 1023 | 10 |
| un milione | un milione | 20 |
| un miliardo | un miliardo | 30 |

Da un milione a un miliardo i dati si moltiplicano per mille, ma bastano dieci confronti in più. Questo è un logaritmo visto da vicino.

## Leggere la complessità dal codice

Non serve cronometrare: si contano i cicli.

- Nessun ciclo: `t[0]` è O(1).
- Un ciclo sugli n elementi: O(n).
- Un ciclo dentro l’altro: O(n²).
- A ogni giro il problema si dimezza: O(log n).
- Due cicli **uno dopo l’altro**: n + n passi, quindi ancora O(n).

```py
def ci_sono_doppi(t):
    for i in range(len(t)):
        for j in range(i + 1, len(t)):
            if t[i] == t[j]:
                return True
    return False

print(ci_sono_doppi([3, 8, 1, 8]), len({3, 8, 1, 8}))
---
True 3
```

La funzione è O(n²) nel caso peggiore. Con un insieme, invece, basta un confronto: se `len(set(t))` è minore di `len(t)`, c’è un doppione, e il costo medio scende a O(n). Cambiare struttura dati vale più che comprare un computer nuovo.

::: Conviene ordinare?
? Hai 1000 nomi in disordine e devi fare una sola ricerca. Conviene ordinare e poi usare la binaria?
Ricerca sequenziale: al massimo 1000 confronti.
Ordinare bene costa circa 1000 × 10, cioè 10 000 operazioni.
Poi la binaria ne aggiunge 10.
= No per una ricerca; sì se le ricerche sono molte, già da qualche decina
:::

## Migliore, medio, peggiore

La ricerca sequenziale può trovare subito: caso migliore, un confronto. In media, se l’elemento c’è, ne servono circa n/2. Si guarda di solito il caso **peggiore**, perché è una promessa: più di così non può andare.

## Il dizionario di carta

Prendi un vocabolario. Un compagno dice una parola; tu puoi solo aprire una pagina e rispondere «prima» o «dopo». Conta le aperture per cinque parole diverse. Calcola il massimo teorico: quante volte puoi dimezzare il numero di pagine? Poi osserva come cerchi davvero: per «zaino» non apri a metà. Quale informazione in più stai usando?
