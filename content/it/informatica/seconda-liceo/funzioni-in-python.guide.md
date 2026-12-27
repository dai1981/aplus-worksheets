## Una macchina con un nome

Una funzione somiglia al distributore di biglietti: inserisci qualcosa, ottieni qualcosa e non devi sapere come è fatto dentro. Puoi usarlo cento volte.

!flow argomenti ; funzione ; risultato | Entrano dei valori, ne esce uno.

## Definire non è eseguire

```py
def area_cerchio(r):
    return round(3.1416 * r * r, 2)

print(area_cerchio(2))
print(area_cerchio(10) + area_cerchio(1))
---
12.57
317.3
```

Le righe sotto `def` non fanno nulla finché qualcuno non chiama la funzione. r è il **parametro**, cioè il posto vuoto; 2, 10 e 1 sono gli **argomenti**, cioè ciò che ci metti.

## return e print: la confusione numero uno

```py
def doppio_a(x):
    print(2 * x)

def doppio_b(x):
    return 2 * x

y = doppio_a(5)
z = doppio_b(5)
print(y, z)
---
10
None 10
```

`doppio_a` mostra 10 a chi guarda lo schermo, ma al programma non consegna niente: y vale None. `doppio_b` consegna il valore, che si può sommare, salvare o passare a un’altra funzione. Regola: le funzioni **calcolano e restituiscono**, il programma principale stampa.

`return` ha anche un secondo effetto: esce subito. Le righe scritte dopo non vengono eseguite.

## Ciò che nasce dentro resta dentro

```py
sconto = 5

def prezzo(p):
    sconto = 20
    return p - sconto

print(prezzo(100), sconto)
---
80 5
```

Ci sono due variabili diverse con lo stesso nome. Quella locale scompare alla fine della chiamata. È una protezione: chi usa la tua funzione non rischia di rovinare le proprie variabili.

## Valori predefiniti

```py
def iva(p, aliquota=22):
    return p * aliquota / 100

print(iva(50), iva(50, 4))
---
11.0 2.0
```

Se il secondo argomento manca, vale 22. I parametri con un valore predefinito vanno scritti per ultimi.

## Una funzione che risponde sì o no

```py
def primo(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True

print([n for n in range(20, 50) if primo(n)])
---
[23, 29, 31, 37, 41, 43, 47]
```

Perché fermarsi alla radice? Se n = a × b, almeno uno dei due fattori non supera la radice di n. E perché `return True` è fuori dal ciclo? Perché si può dire «è primo» solo dopo aver provato **tutti** i divisori. Spostarlo dentro è un errore classico: 25 risulterebbe primo già dopo il divisore 2.

::: Composizione di funzioni
? Sia g(x) = x − 3 e h(x) = x². Quanto valgono h(g(5)) e g(h(5))?
Si parte sempre da dentro.
g(5) vale 2, poi h(2) vale 4.
h(5) vale 25, poi g(25) vale 22.
= 4 e 22: l’ordine conta
:::

## Dividere un problema

Vuoi stampare la pagella di una classe? Tre funzioni piccole battono una grande.

| Funzione | Riceve | Restituisce |
| media | lista di voti | un numero |
| giudizio | un numero | una stringa |
| riga | nome e voti | la riga pronta |

Ognuna si prova da sola. Se la pagella è sbagliata, sai subito dove cercare. Se una funzione non si riesce a descrivere con una frase sola, probabilmente ne contiene due.

## Il laboratorio delle conversioni

Scrivi `in_secondi(ore, minuti, secondi)` e la funzione opposta `in_ore(s)`, che restituisce una stringa come «2:05:09». Attenzione agli zeri davanti. Poi verifica che, andando avanti e indietro, si torni al valore di partenza: è un collaudo che non richiede di conoscere già la risposta.
