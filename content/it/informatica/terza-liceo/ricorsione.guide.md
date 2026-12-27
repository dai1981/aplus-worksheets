## La fila al cinema

Sei in fila e vuoi sapere quante persone hai davanti, ma non vedi nulla. Chiedi a chi ti precede: «quanti ne hai davanti?». Lui fa la stessa domanda al precedente, e così via. Il primo della fila risponde 0. La risposta torna indietro e ognuno aggiunge 1.

C’è tutto: la stessa domanda, un problema **più piccolo di uno**, qualcuno che sa rispondere **subito**.

## Fidarsi della funzione

Per scrivere una funzione ricorsiva non serve seguire tutte le chiamate con la mente. Servono due domande.

1. Qual è il caso così piccolo che la risposta è ovvia?
2. Se qualcuno mi regalasse la risposta per il caso un po’ più piccolo, come la completerei?

Somma delle cifre di un numero: se ha una cifra, è lei stessa. Altrimenti stacco l’ultima, e la somma delle altre me la regala la funzione.

```py
def cifre(n):
    if n < 10:
        return n
    return n % 10 + cifre(n // 10)

print(cifre(7304))
---
14
```

## Scendere e risalire

| Discesa | Risalita |
| cifre(7304) aspetta 4 + … | 4 + 10 dà 14 |
| cifre(730) aspetta 0 + … | 0 + 10 dà 10 |
| cifre(73) aspetta 3 + … | 3 + 7 dà 10 |
| cifre(7) risponde | 7 |

Leggi la prima colonna dall’alto e la seconda dal basso. Le chiamate in sospeso sono impilate come piatti: si riprende dall’ultima.

## Prima o dopo la chiamata?

```py
def giu(n):
    if n == 0:
        return
    print("giù", n)
    giu(n - 1)
    print("su", n)

giu(2)
---
giù 2
giù 1
su 1
su 2
```

Ciò che sta **prima** della chiamata avviene scendendo, ciò che sta **dopo** risalendo, in ordine inverso. Spostare una riga cambia tutto.

## Quando la ricorsione spreca

I numeri di Fibonacci: 0, 1, 1, 2, 3, 5, 8… ognuno è la somma dei due precedenti.

Guarda l’albero delle chiamate per n = 4.

!tree fib_4(fib_3(fib_2(uno,zero),uno),fib_2(uno,zero)) | fib(2) viene calcolato due volte.

Per n = 30 le chiamate sono più di un milione. Il rimedio è ricordare i risultati già trovati.

```py
memo = {0: 0, 1: 1}

def fib(n):
    if n not in memo:
        memo[n] = fib(n - 1) + fib(n - 2)
    return memo[n]

print(fib(30))
---
832040
```

Ora ogni valore si calcola una volta sola. Questa tecnica si chiama **memoizzazione**.

## La torre di Hanoi

Spostare n dischi da un piolo a un altro, uno alla volta, mai un disco grande su uno piccolo. Sembra terribile; con la ricorsione è una frase: sposta gli n − 1 di sopra sul piolo di appoggio, sposta il grande, riporta gli n − 1 sopra di lui.

::: Quante mosse?
? Se per 3 dischi servono 7 mosse, quante ne servono per 5?
Per n dischi: due volte le mosse di n − 1, più una.
4 dischi: 2 × 7 + 1 = 15
5 dischi: 2 × 15 + 1 = 31
= 31 mosse, cioè 2⁵ − 1
:::

## Ricorsione o ciclo?

Per sommare una lista un ciclo è più semplice e consuma meno memoria. La ricorsione brilla quando i dati sono fatti di pezzi simili al tutto: cartelle dentro cartelle, alberi genealogici, commenti con risposte alle risposte. In Python, inoltre, la pila ha un limite di circa mille chiamate.

## Cartelle dentro cartelle

Rappresenta una cartella come una lista: i numeri sono le dimensioni dei file, le liste sono sottocartelle. Esempio: `[120, [30, 45], [10, [5, 5]]]`. Scrivi `peso(c)` che restituisca il totale, qui 215. Suggerimento: per ogni elemento, `isinstance(x, list)` ti dice se devi chiamare di nuovo peso. Poi scrivi `profondita(c)`. Qual è il caso base questa volta?
