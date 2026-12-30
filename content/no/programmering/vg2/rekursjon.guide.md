## Definert ved seg selv
n! = n · (n − 1)! er allerede en funksjon. Rekursiv kode kan ligge så nær matematikken at den nesten er et bevis: basistilfellet er induksjonsstarten, kallet er induksjonssteget.
## Fibonacci, først dumt
```py
teller = 0
def fib(n):
    global teller
    teller += 1
    return n if n < 2 else fib(n - 1) + fib(n - 2)
print(fib(20), teller)
---
6765 21891
```
Nesten 22 000 kall for ett lite tall. fib(18) regnes ut to ganger, fib(17) tre, fib(16) fem.
```py
from functools import lru_cache
@lru_cache(None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)
print(fib(90))
---
2880067194370816120
```
**Memoisering**: Husk svaret første gang. Fra eksponentiell til lineær tid med én linje.
!tree f4(f3(f2,f1),f2(f1,f0)) | Allerede for n = 4 dukker f2 opp to ganger.
## Tilbakesporing
Sudoku og labyrinter: Prøv et valg, gå videre, og *angre* hvis det låser seg.
```py
def summer(tall, mal):
    if mal == 0:
        return []
    if not tall or mal < 0:
        return None
    med = summer(tall[1:], mal - tall[0])
    if med is not None:
        return [tall[0]] + med
    return summer(tall[1:], mal)
print(summer([14, 9, 7, 5, 3], 19))
---
[14, 5]
```
For hvert tall: med eller uten. 2ⁿ muligheter i verste fall. Ved 60 tall er det håpløst uten smartere ideer.
## Fraktaler
En kystlinje blir lengre jo kortere linjal du måler med. Norges kyst er et klassisk eksempel, med fraktal dimensjon rundt 1,5. Regelen er lik på alle skalaer, og rekursjon er det naturlige språket.
## Når løkke er bedre
Python gir opp ved rundt tusen nivåer. Alt rekursivt kan skrives med en egen stabel. Velg det som er *lettest å lese* og trygt for størrelsen du har.
## Mål kysten
Lag Koch-kurven rekursivt, og regn lengden for hvert nivå. Plott lg lengde mot lg steglengde. Gjør så det samme med et kart over en fjord: Mål med passer på 10, 5, 2 og 1 km. Finn dimensjonen til begge. Hva betyr det for spørsmålet «hvor lang *er* Norges kyst»?
