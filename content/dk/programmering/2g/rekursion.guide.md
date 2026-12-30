## Matematisk induktion i forklædning
Vis, at det virker for 0. Vis, at *hvis* det virker for n − 1, så virker det for n. Så virker det for alle. En rekursiv funktion er det samme bevis skrevet som kode.
```py
def potens(a, n):
    if n == 0: return 1
    halv = potens(a, n // 2)
    return halv * halv * (a if n % 2 else 1)

print(potens(2, 10), potens(3, 5))
---
1024 243
```
At halvere n i stedet for at trække 1 fra gør 1.000 kald til omkring 10.
## Mapper i mapper
```py
disk = {"foto": {"ski": 3, "sommer": 5}, "noter": 2}
def tæl(m):
    if isinstance(m, int): return m
    return sum(tæl(x) for x in m.values())

print(tæl(disk))
---
10
```
Prøv at skrive det med løkker. Du ved ikke, *hvor dybt* det går, og så er rekursion den naturlige løsning.
## Kaldtræet afslører prisen
!tree f4(f3(f2,f1),f2(f1,f0)) | De første lag af f(4). f(2) regnes ud to gange.
::: Hvor mange kald?
? f(n) = f(n − 1) + f(n − 2), basis ved 0 og 1
Kald(4) = 1 + kald(3) + kald(2)
1 + 5 + 3
= 9
:::
Med `functools.lru_cache` over funktionen huskes svarene, og f(100) kommer med det samme.
## Halen
Python rydder ikke op i kaldstakken undervejs, heller ikke når det rekursive kald er det sidste. Er dybden større end cirka 1.000, så skriv en løkke eller brug din *egen* stak som liste.
## Tænk i data
Spørg: Hvordan er mine data *bygget*? En liste er tom, eller et element plus en mindre liste. Et træ er tomt, eller en rod med to mindre træer. Funktionen får samme form som data: ét tilfælde for tom, ét for resten. Skriv de to linjer først, og fyld så ind. Det virker overraskende tit.
## Forklar mundtligt
Vælg n = 3. Skriv kaldene nedad, svarene opad, og peg på basistilfældet. Tre minutter, og du har vist både algoritme, stak og kørsel.
