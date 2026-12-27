## L’area di un lago

Dalla carta misuri la larghezza di un lago ogni 100 m: 0, 180, 260, 240, 150, 0 metri. Nessuna primitiva, solo sei numeri. Eppure l’area si può stimare: basta unire i punti con segmenti e sommare i trapezi. L’integrazione numerica nasce per questi casi, oltre che per funzioni come e elevato a −x², che non hanno una primitiva elementare.

::: La stima
? Quanto vale l’area con il metodo dei trapezi?
Gli estremi sono 0: metà di zero è zero.
Somma degli altri: 180 + 260 + 240 + 150 = 830
Per l’ampiezza: 830 × 100
= 83 000 m²
:::

## Rettangoli: quale altezza?

Si può usare il valore a sinistra, a destra o **al centro** della strisciolina. Se la funzione cresce, a sinistra si stima per difetto e a destra per eccesso. Al centro gli errori quasi si compensano.

```py
def f(x):
    return x ** 3

def stime(a, b, n):
    h = (b - a) / n
    sx = sum(f(a + i * h) for i in range(n)) * h
    ce = sum(f(a + (i + 0.5) * h) for i in range(n)) * h
    tr = sx + (f(b) - f(a)) / 2 * h
    return round(sx, 4), round(ce, 4), round(tr, 4)

for n in [4, 8, 16]:
    print(n, stime(0, 2, n))
---
4 (2.25, 3.875, 4.25)
8 (3.0625, 3.9688, 4.0625)
16 (3.5156, 3.9922, 4.0156)
```

Il valore esatto è 4. Osserva gli errori dei trapezi: 0,25; 0,0625; 0,0156. Raddoppiando n, l’errore diventa circa **un quarto**. Con i rettangoli a sinistra si dimezza soltanto.

## Trapezi: sopra o sotto?

Se la curva è concava verso l’alto, la corda sta sopra: stima per eccesso. Se è concava verso il basso, per difetto. Il segno della derivata seconda ti dice da che parte sbagli **senza conoscere** il valore vero.

## Il caso al servizio del calcolo

Monte Carlo: si lanciano punti a caso in un rettangolo e si conta quanti cadono sotto la curva. La frazione, moltiplicata per l’area del rettangolo, stima l’integrale.

```py keep
import random
random.seed(7)
def pi_stimato(n):
    dentro = 0
    for k in range(n):
        x, y = random.random(), random.random()
        if x * x + y * y <= 1:
            dentro = dentro + 1
    return 4 * dentro / n

print([abs(pi_stimato(n) - 3.14159) < 0.1 for n in [10000, 100000]])
---
[True, True]
```

L’errore cala piano: per una cifra in più servono circa **cento volte** più lanci. In una dimensione perde contro i trapezi; vince quando le variabili sono molte, come nel traffico o nella finanza.

## Casuali per finta

`random` parte da un seme e produce sempre la stessa successione. È un vantaggio: chi legge la tua relazione può ripetere l’esperimento identico. Per le password, invece, sarebbe un disastro: si usa il modulo `secrets`.

## Costruire una simulazione

Un modello è un disegno semplificato: dichiara **che cosa trascuri**.

1. Quali grandezze cambiano? Per esempio, la temperatura di una tazza.
2. Con quale regola in un piccolo intervallo? Perde ogni minuto il 5% della differenza con la stanza.
3. Ripeti per molti intervalli.
4. Confronta con una misura vera.

```py
t = 80
minuti = 0
while t > 40:
    t = t - 0.05 * (t - 20)
    minuti = minuti + 1
print(minuti, round(t, 1))
---
22 39.4
```

Se la tazza vera impiega 30 minuti, non è sbagliato il computer: è sbagliato il 5%, oppure manca qualcosa nel modello.

## La mensa delle dodici

Simula una coda: ogni minuto arriva uno studente con probabilità 0,6 e il cuoco ne serve uno con probabilità 0,65. Registra la lunghezza della coda per 60 minuti e ripeti cento volte. Qual è la lunghezza media? E la peggiore? Poi cambia un solo parametro e scrivi una raccomandazione alla preside, indicando con chiarezza i limiti del tuo modello.
